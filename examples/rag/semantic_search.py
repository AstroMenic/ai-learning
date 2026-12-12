"""Step 2: compare embeddings with a rebuildable local document cache."""
import argparse
import json
import math
import os
from pathlib import Path
import sys

from dotenv import load_dotenv
from openai import APIError, OpenAI

from search import load_corpus


def validate_vectors(vectors, count):
    # Reject corrupt vectors before scoring them or saving them in the cache.
    if not isinstance(vectors, list) or len(vectors) != count or not vectors:
        raise ValueError("Embedding count does not match the input.")
    if any(not isinstance(vector, list) or not vector for vector in vectors):
        raise ValueError("Embedding vectors must be nonempty lists.")
    size = len(vectors[0])
    for vector in vectors:
        if len(vector) != size or any(
            isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value)
            for value in vector
        ) or not any(vector):
            raise ValueError("Embedding vectors need equal dimensions, finite numbers, and a nonzero component.")
    return vectors


def embed(client, texts, model):
    if not texts:
        raise ValueError("Provide text to embed.")
    response = client.embeddings.create(model=model, input=texts, encoding_format="float")
    # Response indices keep each vector paired with the text that produced it.
    ordered = sorted(response.data, key=lambda item: item.index)
    if [item.index for item in ordered] != list(range(len(texts))):
        raise ValueError("Embedding response has missing or duplicate input indices.")
    vectors = validate_vectors([item.embedding for item in ordered], len(texts))
    return vectors, response.usage.prompt_tokens


def cosine(left, right):
    if not left or len(left) != len(right):
        raise ValueError("Embedding dimensions differ or are empty.")
    # Normalize lengths so the score compares direction instead of magnitude.
    left_length, right_length = math.hypot(*left), math.hypot(*right)
    if not left_length or not right_length:
        raise ValueError("A zero vector has no cosine similarity.")
    return sum((a / left_length) * (b / right_length) for a, b in zip(left, right))


def document_vectors(client, corpus, model, path):
    # The title gives each paragraph its topic context when it is embedded.
    texts = [passage["title"] + "\n" + passage["text"] for passage in corpus]
    try:
        cache = json.loads(path.read_text())
        # Reuse vectors only for the same model and the same ordered input texts.
        if isinstance(cache, dict) and cache.get("model") == model and cache.get("texts") == texts:
            vectors = validate_vectors(cache.get("vectors"), len(texts))
            return vectors, 0, True
    except (FileNotFoundError, ValueError):
        pass
    vectors, tokens = embed(client, texts, model)
    path.parent.mkdir(parents=True, exist_ok=True)
    # shortcut: one local cache writer; use unique temporary files before concurrent builds.
    temporary = path.with_suffix(".tmp")
    try:
        temporary.write_text(json.dumps({"model": model, "texts": texts, "vectors": vectors}))
        # Keep the previous cache until the complete new file has been written.
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)
    return vectors, tokens, False


def search(query, corpus, client, model, cache_path):
    if not query.strip():
        raise ValueError("Enter a nonempty question.")
    vectors, document_tokens, cached = document_vectors(client, corpus, model, cache_path)
    # Embed the original wording; this path does not use the keyword filter.
    query_vectors, query_tokens = embed(client, [query.strip()], model)
    # Keep vectors paired with their source passages so IDs and links survive ranking.
    scored = [(cosine(query_vectors[0], vector), passage)
              for vector, passage in zip(vectors, corpus)]
    results = sorted(scored, key=lambda result: -result[0])[:3]
    return results, {"documents": document_tokens, "query": query_tokens, "cached": cached}


def configured_model():
    # Terminal environment variables take precedence over the local .env file.
    load_dotenv(Path(__file__).with_name(".env"), override=False)
    if not os.environ.get("OPENAI_API_KEY", "").strip():
        raise ValueError("Set OPENAI_API_KEY in examples/rag/.env or your terminal.")
    model = os.environ.get("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small").strip()
    if not model:
        raise ValueError("Set a nonempty OPENAI_EMBEDDING_MODEL or remove the override.")
    return model


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="Question to embed, in quotes.")
    args = parser.parse_args()
    folder = Path(__file__).resolve().parent
    try:
        model = configured_model()
        corpus = load_corpus(folder / "corpus.json")
        with OpenAI(timeout=60.0, max_retries=0) as client:
            results, usage = search(args.query, corpus, client, model, folder / ".cache/embeddings.json")
    except APIError as error:
        print(f"Embedding request failed ({type(error).__name__}). Check your key, credits, "
              "model access, and connection.", file=sys.stderr)
        return 1
    except (OSError, ValueError) as error:
        print(f"Could not search: {error}", file=sys.stderr)
        return 1
    print(f"Embedding model: {model}")
    print("Document vectors: cache reused." if usage["cached"]
          else f"Document embedding input tokens: {usage['documents']}")
    print(f"Query embedding input tokens: {usage['query']}")
    for rank, (score, passage) in enumerate(results, 1):
        print(f"\n{rank}. {passage['id']} | {passage['title']}")
        print(f"Cosine similarity: {score:.3f}")
        print(passage["text"])
        print(f"Source: https://astromenic.github.io/ai-learning/{passage['source']}")
    print("\nSimilarity ranks candidates; it does not establish that an answer is present.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
