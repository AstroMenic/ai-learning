"""Inspect the keyword baseline on questions with known supporting passages."""
import json
from pathlib import Path

from search import load_corpus, search


def main():
    folder = Path(__file__).resolve().parent
    corpus = load_corpus(folder / "corpus.json")
    questions = json.loads((folder / "questions.json").read_text())
    hits = total = 0
    for case in questions:
        # A retrieval hit means a known supporting source ID reached the results.
        found = [passage["id"] for _, passage in search(case["query"], corpus)]
        expected = set(case["expected_ids"])
        # Review unanswerable questions separately from the hit-rate calculation.
        if expected:
            total += 1
            hit = bool(expected.intersection(found))
            hits += hit
            status = "HIT" if hit else "MISS"
        else:
            status = "REVIEW" if found else "NO MATCH"
        print(f"{status}: {case['query']} -> {', '.join(found) or '(none)'}")
    print(f"\nAnswerable questions with a supporting passage in the top 3: {hits}/{total}")
    print("REVIEW means words matched a question labeled unanswerable in this snapshot.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
