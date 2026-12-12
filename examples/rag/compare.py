"""Compare keyword and embedding rankings on the same nine questions."""
import json
from pathlib import Path
import sys

from openai import APIError, OpenAI

from search import load_corpus, search as keyword_search
from semantic_search import configured_model, search as embedding_search


def main():
    folder = Path(__file__).resolve().parent
    keyword_hits = embedding_hits = total = document_tokens = query_tokens = 0
    try:
        model = configured_model()
        corpus = load_corpus(folder / "corpus.json")
        questions = json.loads((folder / "questions.json").read_text())
        with OpenAI(timeout=60.0, max_retries=0) as client:
            # Both methods use the same corpus and question labels.
            for case in questions:
                keywords = [p["id"] for _, p in keyword_search(case["query"], corpus)]
                results, usage = embedding_search(case["query"], corpus, client, model,
                                                  folder / ".cache/embeddings.json")
                embeddings = [p["id"] for _, p in results]
                expected = set(case["expected_ids"])
                # Only answerable questions contribute to the hit-rate denominator.
                if expected:
                    total += 1
                    keyword_hits += bool(expected.intersection(keywords))
                    embedding_hits += bool(expected.intersection(embeddings))
                print(f"{case['query']}")
                print(f"  Keywords: {', '.join(keywords) or '(none)'}")
                print(f"  Embeddings: {', '.join(embeddings)}")
                if not expected:
                    print("  REVIEW: this question is labeled unanswerable in the corpus.")
                # Reused document vectors contribute zero new document tokens.
                document_tokens += usage["documents"]
                query_tokens += usage["query"]
    except APIError as error:
        print(f"Comparison request failed ({type(error).__name__}). Check your key, credits, "
              "model access, and connection.", file=sys.stderr)
        return 1
    except (OSError, ValueError) as error:
        print(f"Could not compare: {error}", file=sys.stderr)
        return 1
    print(f"\nEmbedding model: {model}")
    print(f"Keyword hits: {keyword_hits}/{total}")
    print(f"Embedding hits: {embedding_hits}/{total}")
    print(f"Embedding input tokens: {document_tokens} documents / {query_tokens} queries")
    print("Inspect the sources; these scores do not establish answer quality.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
