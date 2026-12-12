"""Check comparison output with simulated vectors, not model quality."""
import contextlib
import io
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import compare
import test_semantic_search as fixtures


class ComparisonTests(unittest.TestCase):
    def test_reports_both_methods_and_reuses_one_document_batch(self):
        fixture = fixtures.SemanticTests()
        client, requests = fixture.client(
            [fixture.response([[1, 0]] * 9)] + [fixture.response([[1, 0]])] * 9)
        with tempfile.TemporaryDirectory() as folder, client:
            here = Path(__file__).resolve().parent
            for name in ("corpus.json", "questions.json"):
                Path(folder, name).write_text((here / name).read_text())
            out = io.StringIO()
            with (
                patch.dict(os.environ, {"OPENAI_API_KEY": "test-only",
                                        "OPENAI_EMBEDDING_MODEL": "test-embedding"}, clear=True),
                patch("compare.__file__", str(Path(folder, "compare.py"))),
                patch("semantic_search.__file__", str(Path(folder, "semantic_search.py"))),
                patch("compare.OpenAI", return_value=client),
                contextlib.redirect_stdout(out),
            ):
                code = compare.main()
        self.assertEqual(code, 0)
        self.assertEqual(len(requests), 10)
        self.assertIn("Keyword hits: 6/7", out.getvalue())
        self.assertIn("Embedding hits: 3/7", out.getvalue())
        self.assertIn("wipe thread", out.getvalue())
        self.assertIn("REVIEW", out.getvalue())


if __name__ == "__main__":
    unittest.main()
