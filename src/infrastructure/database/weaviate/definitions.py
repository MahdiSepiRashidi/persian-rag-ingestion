from typing import List, Dict, Any
import weaviate.classes as wvc

# =============================================================
# 1. Page – HAS VECTOR (from text)
# =============================================================

PAGE_DEFINITION = {
    "name": "Page",
    "description": "Extracted page with vector embedding",
    "properties": [
        wvc.config.Property(
            name="object_id",
            data_type=wvc.config.DataType.TEXT,
            index_filterable=True
        ),
        wvc.config.Property(
            name="document_id",
            data_type=wvc.config.DataType.TEXT,
            index_filterable=True
        ),
        wvc.config.Property(
            name="summary",
            data_type=wvc.config.DataType.TEXT
        ),
        wvc.config.Property(
            name="pagenum",
            data_type=wvc.config.DataType.INT
        ),
        wvc.config.Property(
            name="object_type",
            data_type=wvc.config.DataType.TEXT
        ),
        wvc.config.Property(
            name="created_at",
            data_type=wvc.config.DataType.DATE
        ),
        
    ],
    "vector_config": wvc.config.Configure.Vectors.text2vec_huggingface(
        name="miniLM",
        model="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
        source_properties=["text"],
        vectorize_collection_name=False,
        wait_for_model=True
    ),
    "multi_tenancy_config": wvc.config.Configure.multi_tenancy(
        enabled=True,
        auto_tenant_creation=True
    ),
    "reranker_config": wvc.config.Configure.Reranker.cohere(model="rerank-multilingual-v3.0")
}

INGESTION_JOB_DEFINITION = {
    "name": "IngestionJob",
    "description": "to keep track of ingestion files",
    "properties": [
        wvc.config.Property(
            name="object_id",
            data_type=wvc.config.DataType.TEXT,
            index_filterable=True
        ),
        wvc.config.Property(
            name="status",
            data_type=wvc.config.DataType.TEXT,
            index_filterable=True
        ),
        wvc.config.Property(
            name="message",
            data_type=wvc.config.DataType.TEXT,
            index_filterable=True
        ),
        ]
}

# =============================================================
# Helper
# =============================================================
def weaviate_schema_classes() -> List[Dict[str, Any]]:
    return [PAGE_DEFINITION, INGESTION_JOB_DEFINITION]