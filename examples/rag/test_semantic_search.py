"""Real SDK, simulated embedding responses, and disposable local caches."""
import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import httpx2
from openai import APIError, OpenAI
import semantic_search


CORPUS = [
    {"id": "a", "title": "Alpha", "text": "First passage"},
    {"id": "b", "title": "Beta", "text": "Second passage"},
    {"id": "c", "title": "Gamma", "text": "Third passage"},
]


class SemanticTests(unittest.TestCase):
    @staticmethod
    def response(vectors, indices=None):
        if indices is None:
            indices = range(len(vectors))
        return {"object": "list", "model": "test-embedding",
                "data": [{"object": "embedding", "index": index, "embedding": vector}
                         for index, vector in zip(indices, vectors)],
                "usage": {"prompt_tokens": 12, "total_tokens": 12}}

    def client(self, bodies, status=200):
        requests = []

        def respond(request):
            requests.append(json.loads(request.content))
            return httpx2.Response(status, json=bodies[len(requests) - 1])

        client = OpenAI(api_key="test-only", max_retries=0,
                        http_client=httpx2.Client(transport=httpx2.MockTransport(respond)))
        return client, requests

    def test_cosine_handles_nonunit_vectors_and_rejects_invalid_dimensions(self):
        self.assertAlmostEqual(semantic_search.cosine([3, 4], [6, 8]), 1.0)
        self.assertAlmostEqual(semantic_search.cosine([1, 0], [0, 1]), 0.0)
        self.assertAlmostEqual(semantic_search.cosine([1, 0], [-1, 0]), -1.0)
        for left, right in (([0, 0], [1, 0]), ([1], [1, 0])):
            with self.subTest(left=left, right=right), self.assertRaises(ValueError):
                semantic_search.cosine(left, right)

    def test_embedding_response_is_reordered_by_input_index(self):
        client, requests = self.client([self.response([[0, 1], [1, 0]], [1, 0])])
        with client:
            vectors, tokens = semantic_search.embed(client, ["first", "second"], "test-embedding")
        self.assertEqual(vectors, [[1, 0], [0, 1]])
        self.assertEqual(tokens, 12)
        self.assertEqual(requests[0]["input"], ["first", "second"])

    def test_invalid_embedding_responses_are_rejected(self):
        cases = [self.response([[1, 0]], [1]),
                 self.response([[1, 0], [0, 1]], [0, 0]),
                 self.response([[0, 0], [1, 0]]),
                 self.response([[1, 0], [1]])]
        for body in cases:
            with self.subTest(body=body):
                client, requests = self.client([body])
                with client, self.assertRaises(ValueError):
                    semantic_search.embed(client, ["first", "second"], "test-embedding")

    def test_search_reuses_document_vectors_but_embeds_each_question(self):
        client, requests = self.client([self.response([[1, 0], [0, 1], [-1, 0]]),
                                        self.response([[1, 0]]), self.response([[0, 1]])])
        with tempfile.TemporaryDirectory() as folder, client:
            cache = Path(folder, "embeddings.json")
            first, first_usage = semantic_search.search("Question?", CORPUS, client, "test-embedding", cache)
            second, second_usage = semantic_search.search("Another question?", CORPUS, client, "test-embedding", cache)
        self.assertEqual([p["id"] for _, p in first], ["a", "b", "c"])
        self.assertEqual([p["id"] for _, p in second], ["b", "a", "c"])
        self.assertEqual(first_usage, {"documents": 12, "query": 12, "cached": False})
        self.assertEqual(second_usage, {"documents": 0, "query": 12, "cached": True})
        self.assertEqual(len(requests), 3)
        self.assertEqual(requests[0]["input"],
                         ["Alpha\nFirst passage", "Beta\nSecond passage", "Gamma\nThird passage"])
        self.assertEqual(requests[1]["input"], ["Question?"])
        self.assertEqual(requests[0]["model"], "test-embedding")

    def test_model_and_text_changes_rebuild_the_document_cache(self):
        client, requests = self.client([self.response([[1, 0], [0, 1], [-1, 0]])] * 3)
        with tempfile.TemporaryDirectory() as folder, client:
            cache = Path(folder, "embeddings.json")
            semantic_search.document_vectors(client, CORPUS, "test-embedding", cache)
            semantic_search.document_vectors(client, CORPUS, "other-model", cache)
            changed = [{**CORPUS[0], "text": "Edited passage"}, *CORPUS[1:]]
            semantic_search.document_vectors(client, changed, "other-model", cache)
        self.assertEqual(len(requests), 3)
        self.assertEqual(requests[1]["model"], "other-model")
        self.assertEqual(requests[2]["input"][0], "Alpha\nEdited passage")

    def test_corrupt_cache_is_rebuilt(self):
        metadata = {"model": "test-embedding",
                    "texts": ["Alpha\nFirst passage", "Beta\nSecond passage", "Gamma\nThird passage"]}
        corrupt = ["{", json.dumps({**metadata, "vectors": [[float("nan"), 1], [0, 1], [1, 0]]}),
                   json.dumps({**metadata, "vectors": [[0, 0], [0, 1], [1, 0]]})]
        for content in corrupt:
            with self.subTest(content=content):
                client, requests = self.client([self.response([[1, 0], [0, 1], [-1, 0]])])
                with tempfile.TemporaryDirectory() as folder, client:
                    cache = Path(folder, "embeddings.json")
                    cache.write_text(content)
                    vectors, tokens, cached = semantic_search.document_vectors(client, CORPUS, "test-embedding", cache)
                    self.assertEqual(vectors[0], [1, 0])
                    self.assertFalse(cached)
                    self.assertEqual(len(requests), 1)
                    self.assertEqual(len(json.loads(cache.read_text())["vectors"]), 3)

    def test_failed_rebuild_keeps_the_previous_cache(self):
        client, requests = self.client([{"error": {"message": "private-provider-detail"}}], status=500)
        with tempfile.TemporaryDirectory() as folder, client:
            cache = Path(folder, "embeddings.json")
            previous = json.dumps({"model": "old-model", "texts": [], "vectors": []})
            cache.write_text(previous)
            with self.assertRaises(APIError):
                semantic_search.document_vectors(client, CORPUS, "test-embedding", cache)
            self.assertEqual(cache.read_text(), previous)

    def test_blank_query_makes_no_api_request(self):
        client, requests = self.client([])
        with tempfile.TemporaryDirectory() as folder, client, self.assertRaises(ValueError):
            semantic_search.search("   ", CORPUS, client, "test-embedding", Path(folder, "cache.json"))
        self.assertEqual(requests, [])

    def test_cli_rejects_a_missing_key_without_exposing_provider_details(self):
        client, requests = self.client([{"error": {"message": "private-provider-detail"}}], status=401)
        with tempfile.TemporaryDirectory() as folder, client:
            Path(folder, "corpus.json").write_text(Path(__file__).with_name("corpus.json").read_text())
            for environment, expected in (({}, "OPENAI_API_KEY"), ({"OPENAI_API_KEY": "test-only"}, "AuthenticationError")):
                out, err = io.StringIO(), io.StringIO()
                with (
                    patch.dict(os.environ, environment, clear=True),
                    patch("semantic_search.__file__", str(Path(folder, "semantic_search.py"))),
                    patch("sys.argv", ["semantic_search.py", "Question?"]),
                    patch("semantic_search.OpenAI", return_value=client),
                    contextlib.redirect_stdout(out), contextlib.redirect_stderr(err),
                ):
                    self.assertEqual(semantic_search.main(), 1)
                self.assertIn(expected, err.getvalue())
                self.assertNotIn("private-provider-detail", out.getvalue() + err.getvalue())
        self.assertEqual(len(requests), 1)


if __name__ == "__main__":
    unittest.main()
