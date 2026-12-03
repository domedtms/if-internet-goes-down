"""Index short UTF-8 notes and print source passages for a local chat model."""

import argparse
import hashlib
import http.client
import json
import math
import re
import sys
import tempfile
from pathlib import Path

MODEL = "qwen3-embed-q8-b12774"
INDEX = Path("notes-index.json")
NOTES = Path("notes")


def embed(text):
    """Use a direct loopback connection, independent of HTTP proxy settings."""
    body = json.dumps({"model": MODEL, "input": text, "encoding_format": "float"})
    client = http.client.HTTPConnection("127.0.0.1", 8081, timeout=180)
    try:
        client.request("POST", "/v1/embeddings", body, {"Content-Type": "application/json"})
        response = client.getresponse()
        if response.status != 200:
            raise ValueError(f"Embedding server returned HTTP {response.status}. Check its terminal.")
        data = json.load(response)
    finally:
        client.close()
    vector = data["data"][0]["embedding"]
    if len(vector) != 1024 or not all(math.isfinite(x) for x in vector):
        raise ValueError("Expected 1024 finite values. Check the embedding model and pooling.")
    return vector


def read_notes():
    files = {path.name: path.read_bytes() for path in sorted(NOTES.glob("*.txt")) if path.is_file()}
    if not files:
        raise ValueError("Place UTF-8 .txt files in notes/ first.")
    hashes = {name: hashlib.sha256(raw).hexdigest() for name, raw in files.items()}
    return files, hashes


def build(files, hashes):
    passages = []
    for name, raw in files.items():
        paragraphs = re.split(r"\n[ \t]*\n(?:[ \t]*\n)*", raw.decode("utf-8-sig").replace("\r\n", "\n").strip())
        for number, text in enumerate(paragraphs, 1):
            if not text.strip():
                continue
            source = f"{name} §{number}"
            if len(text.encode("utf-8")) > 600:
                raise ValueError(f"Split {source} at a sentence boundary with a blank line (600 bytes max).")
            passages.append({"source": source, "text": text, "vector": embed(text)})
    if not passages:
        raise ValueError("The notes contain no text.")
    with tempfile.TemporaryDirectory(dir=INDEX.parent) as directory:
        temporary = Path(directory) / INDEX.name
        with temporary.open("w", encoding="utf-8") as out:
            json.dump({"model": MODEL, "files": hashes, "passages": passages}, out, ensure_ascii=False)
        temporary.replace(INDEX)
    print(f"{len(passages)} passages → {INDEX}")


def find(question, hashes):
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    if hashes != index["files"] or index["model"] != MODEL:
        raise ValueError("Source files or embedding configuration changed. Run build again.")
    if not question.strip() or len(question.encode("utf-8")) > 400:
        raise ValueError("Use a short question (1–400 UTF-8 bytes).")
    query = embed("Instruct: Find passages that answer the question.\nQuery: " + question)

    # This endpoint returns unit vectors, so their dot product gives cosine similarity.
    def score(passage):
        return sum(a * b for a, b in zip(query, passage["vector"]))

    print(question)
    for passage in sorted(index["passages"], key=score, reverse=True)[:3]:
        print(f"\n[{passage['source']}]\n{passage['text']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("build")
    commands.add_parser("find").add_argument("question")
    args = parser.parse_args()
    files, hashes = read_notes()
    if args.command == "build":
        build(files, hashes)
    else:
        find(args.question, hashes)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, IndexError, http.client.HTTPException) as error:
        sys.exit(str(error))
