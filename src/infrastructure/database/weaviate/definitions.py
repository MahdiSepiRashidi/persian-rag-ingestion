from typing import List, Dict, Any

# =============================================================
# 1. Document – NO VECTOR, NO INDEX
# =============================================================
DOCUMENT_CLASS: Dict[str, Any] = {
    "class": "Document",
    "description": "Metadata of an uploaded document (no vector)",
    "vectorizer": "none",                    # No auto-vectorization
    "vectorIndexConfig": {
        "skip": True                         # Critical: disables HNSW index
    },
    "properties": [
        {
            "name": "internal_id",
            "dataType": ["string"],
            "indexFilterable": True,
            "indexSearchable": True
        },
        {
            "name": "document_id",
            "dataType": ["string"],
            "indexFilterable": True,
            "indexSearchable": False
        },
        {
            "name": "organization_id",
            "dataType": ["string"],
            "indexFilterable": True,
            "indexSearchable": False
        },
        {
            "name": "file_name",
            "dataType": ["string"]
        },
        {
            "name": "file_type",
            "dataType": ["string"]
        },
        {
            "name": "file_url",
            "dataType": ["string"]
        },
        {
            "name": "page_count",
            "dataType": ["int"]
        },
        {
            "name": "created_at",
            "dataType": ["date"]
        }
    ]
}

# =============================================================
# 2. Content – HAS VECTOR (from text)
# =============================================================
CONTENT_CLASS: Dict[str, Any] = {
    "class": "Content",
    "description": "Extracted page/chunk with vector embedding",
    "vectorizer": "text2vec-huggingface",   # or "text2vec-openai", etc.
    "vectorIndexConfig": {
        "distance": "cosine",                # standard for normalized embeddings
        "efConstruction": 128,               # build-time quality
        "maxConnections": 64,                # HNSW connectivity
        "ef": -1,                            # auto-tune at query time
        "cleanupIntervalSeconds": 300,
        "dynamicEfMin": 100,
        "dynamicEfMax": 500,
        "dynamicEfFactor": 8,
        "flatSearchCutoff": 40000            # brute-force for small datasets
    },
    "properties": [

        {
            "name": "content_id",
            "dataType": ["string"],
            "indexFilterable": True
        },
        {
            "name": "document_id",
            "dataType": ["string"],
            "indexFilterable": True
        },
        {
            "name": "text",
            "dataType": ["text"],
            "moduleConfig": {
                "text2vec-transformers": {"skip": False}
            }
        },
        {
            "name": "pagenum",
            "dataType": ["int"]
        },
        {
            "name": "content_type",
            "dataType": ["string"]
        },
        {
            "name": "image_url",
            "dataType": ["string"]
        },
        {
            "name": "created_at",
            "dataType": ["date"]
        },
        # Reference to parent Document
        {
            "name": "hasDocument",
            "dataType": ["Document"],
            "description": "Back-reference to the parent document"
        }
    ]
}

# =============================================================
# Helper
# =============================================================
def weaviate_schema_classes() -> List[Dict[str, Any]]:
    return [DOCUMENT_CLASS, CONTENT_CLASS]