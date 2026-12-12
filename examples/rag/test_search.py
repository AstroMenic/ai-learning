"""Offline checks for the keyword-search milestone."""
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from search import keywords, load_corpus, search


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


class SearchTests(unittest.TestCase):
    def test_ranks_distinct_matches_and_keeps_ties_in_corpus_order(self):
        passages = [
            {"id": "first", "title": "One", "text": "alpha alpha alpha"},
            {"id": "best", "title": "Two", "text": "alpha beta"},
            {"id": "third", "title": "Three", "text": "beta"},
            {"id": "fourth", "title": "Four", "text": "alpha"},
        ]
        results = search("alpha beta", passages)
        self.assertEqual([(score, p["id"]) for score, p in results],
                         [(2, "best"), (1, "first"), (1, "third")])

    def test_normalizes_case_punctuation_and_common_words(self):
        self.assertEqual(keywords("How do I start a NEW conversation?"),
                         {"start", "new", "conversation"})

    def test_blank_common_word_and_unmatched_queries_return_no_results(self):
        passages = [{"title": "Conversation", "text": "Start fresh."}]
        for query in ("", "the and", "penguins"):
            with self.subTest(query=query):
                self.assertEqual(search(query, passages), [])

    def test_rejects_invalid_corpus_data(self):
        valid = {"id": "one", "title": "Title",
                 "source": "notes/page.html#section", "text": "Text"}
        for data in ({}, [], ["text"], [{**valid, "text": " "}], [valid, valid]):
            with self.subTest(data=data), tempfile.TemporaryDirectory() as folder:
                path = Path(folder, "corpus.json")
                path.write_text(json.dumps(data))
                with self.assertRaises(ValueError):
                    load_corpus(path)

    def test_corpus_sources_have_existing_anchors(self):
        class Anchors(HTMLParser):
            def __init__(self):
                super().__init__()
                self.ids = set()

            def handle_starttag(self, tag, attrs):
                attrs = dict(attrs)
                if "id" in attrs:
                    self.ids.add(attrs["id"])

        for passage in load_corpus(HERE / "corpus.json"):
            path, anchor = passage["source"].split("#")
            source = ROOT / path
            self.assertTrue(source.is_file(), passage["source"])
            parser = Anchors()
            parser.feed(source.read_text())
            self.assertIn(anchor, parser.ids)

    def test_cli_finds_a_passage_from_another_working_directory(self):
        with tempfile.TemporaryDirectory() as folder:
            result = subprocess.run([sys.executable, str(HERE / "search.py"),
                                     "new conversation"], cwd=folder,
                                    capture_output=True, text=True, timeout=5)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("chatbot-new", result.stdout)
        self.assertIn("https://astromenic.github.io/ai-learning/notes/", result.stdout)

    def test_cli_reports_no_matches_without_claiming_no_answer_exists(self):
        result = subprocess.run([sys.executable, str(HERE / "search.py"),
                                 "penguin migration"], capture_output=True, text=True, timeout=5)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("No keyword matches", result.stdout)
        self.assertIn("does not prove", result.stdout)

    def test_evaluation_exposes_a_paraphrase_miss_and_an_unrelated_match(self):
        result = subprocess.run([sys.executable, str(HERE / "evaluate.py")],
                                capture_output=True, text=True, timeout=5)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("MISS: wipe thread", result.stdout)
        self.assertIn("REVIEW: chatbot refund", result.stdout)


if __name__ == "__main__":
    unittest.main()
