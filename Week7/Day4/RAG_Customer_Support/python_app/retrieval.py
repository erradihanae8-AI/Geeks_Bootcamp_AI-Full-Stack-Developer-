
import json
import re
import hashlib
from pathlib import Path


DATA_FILE = Path(__file__).parent / "policies.json"


def normalize_text(text):
    """Normalize text and map common synonyms."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    synonyms = {
        "parcel": "delivery",
        "package": "delivery",
        "shipment": "delivery",
        "forever": "delayed",
        "slow": "delayed",
        "late": "delayed",
        "taking": "delayed"
    }

    words = text.split()
    words = [synonyms.get(word, word) for word in words]

    return " ".join(words)

def load_documents():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def make_source_id(document):
    """Generate a source ID that changes when the passage changes."""
    content = document["section"] + document["text"]
    digest = hashlib.sha256(content.encode("utf-8")).hexdigest()[:8]
    return f"policy-{document['section']}-{digest}"


def search_chunks(query, top_k=3):
    documents = load_documents()
    query_words = set(normalize_text(query).split())

    stop_words = {
        "the", "a", "an", "is", "are", "do", "does",
        "what", "how", "i", "my", "to", "for", "of",
        "and", "after", "this", "have", "now"
    }

    query_words -= stop_words

    matches = []

    for document in documents:
        searchable_text = normalize_text(
            document["title"] + " " + document["text"]
        )

        document_words = set(searchable_text.split())

        score = len(query_words.intersection(document_words))

        if score > 0:
            matches.append({
                "section": document["section"],
                "title": document["title"],
                "text": document["text"],
                "keyword_score": score,
                "source_id": make_source_id(document)
            })

    matches.sort(
        key=lambda item: item["keyword_score"],
        reverse=True
    )

    return matches[:top_k]
