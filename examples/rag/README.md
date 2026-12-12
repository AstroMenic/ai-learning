# Embeddings, search, and RAG · Step 2

Search a small collection of our AI Learning guides and inspect the matching passages. This first milestone uses keyword matching. It makes no network requests, generates no answers, and requires no API key or installed packages.

Read the [walkthrough](../../notes/embeddings-search-and-rag.html). Step 2 adds embedding search over the same collection. Grounded answer generation can follow after comparing retrieval.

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

## Keyword checks

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s examples/rag -p test_search.py -v
```

Eight tests cover ranking, ties, normalization, empty queries, invalid corpus data, source anchors, command-line behavior, and the known evaluation failures. They establish program behavior on these cases; they do not establish model quality or semantic search performance.

## Step 2: embedding search

The [keyword checkpoint](https://github.com/AstroMenic/ai-learning/tree/0f929dbf404fe05a72c247c80eff1b0452cbc5b2/examples/rag) preserves Step 1. To try embeddings, use an OpenAI API account/key with credits and access to `text-embedding-3-small`. From the repository root:

```sh
python3 -m venv examples/rag/.venv
source examples/rag/.venv/bin/activate
python -m pip install -r examples/rag/requirements.txt
cp -n examples/rag/.env.example examples/rag/.env
```

The copy preserves an existing file. Edit `examples/rag/.env` locally:

```dotenv
OPENAI_API_KEY=your-key-here
OPENAI_EMBEDDING_MODEL=text-embedding-3-small
```

Terminal environment variables override the file. Keep real credentials out of public files and commits.

```sh
python examples/rag/semantic_search.py "wipe thread"
python examples/rag/semantic_search.py "new conversation"
```

The program sends document titles/text to OpenAI when building the cache, and sends each question for embedding. It prints the model, input-token usage, cache status, cosine scores, passages, and source links. It generates no answer.

The cache is `examples/rag/.cache/embeddings.json`, ignored by Git. Matching model and document strings reuse it; changes rebuild it. This simple cache assumes one local writer. Each question still makes an API request. The top three scores are candidates, including for questions with no answer in the corpus.

## Compare the methods

```sh
python examples/rag/compare.py
```

This embeds all nine questions, plus one document batch if the cache needs rebuilding. It prints both rankings, counts known supporting passages among the top three, and reports embedding input-token usage. No live embedding result has been recorded; inspect your actual run before drawing conclusions about quality or cost.

## All checks, with the environment active

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s examples/rag -v
```

Eighteen tests use the real SDK with simulated responses and temporary caches. They cover response indices, vector validation, cosine ranking, cache reuse/invalidation, safe replacement after successful embedding, failures, and comparison output. They make no paid requests. Run `deactivate` when finished.

## Runnable checkpoints

- [Step 1: keyword baseline](https://github.com/AstroMenic/ai-learning/tree/0f929dbf404fe05a72c247c80eff1b0452cbc5b2/examples/rag).
- [Step 2: embedding search and comparison](https://github.com/AstroMenic/ai-learning/tree/395e472753a053dd99f9ffc982f0456755bbd05f/examples/rag).
