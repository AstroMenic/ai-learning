# Embeddings, search, and RAG · Step 1

Search a small collection of our AI Learning guides and inspect the matching passages. This first milestone uses keyword matching. It makes no network requests, generates no answers, and requires no API key or installed packages.

Read the [walkthrough](../../notes/embeddings-search-and-rag.html). Embeddings and grounded answer generation can build on the same collection in later increments.

## Run

Use Python 3.10 or newer. From the repository root:

```sh
python3 examples/rag/search.py "new conversation"
```

The command prints up to three passages, their distinct keyword-match counts, and links to the source sections. It also works from another folder when you provide the script's absolute path.

Try a workplace question and a coding question:

```sh
python3 examples/rag/search.py "missing owners deadlines"
python3 examples/rag/search.py "text length limit"
```

Then inspect the limitations:

```sh
python3 examples/rag/search.py "wipe thread"
python3 examples/rag/search.py "chatbot refund"
```

The first query is intended to mean starting a fresh conversation, but its words do not match our passages. The second returns a chatbot passage that contains no refund information. Read the source; a match count is not evidence that the passage answers the question.

## Collection and questions

- `corpus.json`: nine selected paragraphs, three from each of our existing guides. Each has a stable ID, section title, source path and anchor, and the original paragraph text.
- `questions.json`: nine manually labeled questions. Seven have a known supporting passage; two have no answer in this collection. These are a small learning set, not a measure of general search quality.

The text snapshot was taken on 12 December 2026 from [commit 3612051](https://github.com/AstroMenic/ai-learning/tree/3612051/notes). The corpus does not update automatically when the source guides change. Source links open the current published pages; use that commit to inspect the original version.

## Inspect the baseline

```sh
python3 examples/rag/evaluate.py
```

`HIT` means a known supporting passage appears in the top three results. `MISS` means it does not. For a question labeled unanswerable, `REVIEW` means words still matched a passage; `NO MATCH` means none matched. Neither label is a generated answer.

The recorded baseline finds supporting passages for 6 of 7 answerable questions. It misses `wipe thread` and flags `chatbot refund` for review. Keep these questions when comparing embeddings later.

## Offline checks

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s examples/rag -v
```

Eight tests cover ranking, ties, normalization, empty queries, invalid corpus data, source anchors, command-line behavior, and the known evaluation failures. They establish program behavior on these cases; they do not establish model quality or semantic search performance.
