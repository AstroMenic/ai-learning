"""Step 1: inspect keyword matches before adding embeddings or generation."""
import argparse
import json
from pathlib import Path
import re
import sys


# Ignore common words so they do not dominate simple overlap scores.
COMMON_WORDS = set(
    "a an and are as at be by can do for from how i in is it of on or "
    "that the this to was we what when where which with you your".split()
)


def keywords(text):
    # A set counts repeated words once; casefold makes matching case-insensitive.
    return set(re.findall(r"\w+", text.casefold())) - COMMON_WORDS


def load_corpus(path):
    passages = json.loads(path.read_text())
    if not isinstance(passages, list) or not passages:
        raise ValueError("Corpus must be a nonempty list of passages.")
    for passage in passages:
        if not isinstance(passage, dict) or any(
            not isinstance(passage.get(key), str) or not passage[key].strip()
            for key in ("id", "title", "source", "text")
        ):
            raise ValueError("Each passage needs a nonempty id, title, source, and text.")
    # Unique IDs let the evaluator identify a specific supporting passage.
    ids = [passage["id"] for passage in passages]
    if len(ids) != len(set(ids)):
        raise ValueError("Passage IDs must be unique.")
    return passages


def search(query, passages):
    terms = keywords(query)
    scored = []
    for passage in passages:
        # The intersection contains query words also found in this passage.
        score = len(terms & keywords(passage["title"] + " " + passage["text"]))
        if score:
            scored.append((score, passage))
    # shortcut: count shared words; compare embeddings on the same questions next.
    # Negating the score puts the largest counts first; keep at most three.
    return sorted(scored, key=lambda result: -result[0])[:3]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="Search words or a question, in quotes.")
    args = parser.parse_args()
    try:
        # Find the corpus beside the script, regardless of the working directory.
        passages = load_corpus(Path(__file__).with_name("corpus.json"))
    except (OSError, ValueError) as error:
        print(f"Could not load corpus: {error}", file=sys.stderr)
        return 1
    results = search(args.query, passages)
    if not results:
        print("No keyword matches. This does not prove the documents contain no answer.")
        return 0
    for rank, (score, passage) in enumerate(results, 1):
        print(f"\n{rank}. {passage['id']} | {passage['title']}")
        print(f"Distinct keyword matches: {score}")
        print(passage["text"])
        print(f"Source: https://astromenic.github.io/ai-learning/{passage['source']}")
    print("\nA keyword match does not prove the passage answers the question.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
