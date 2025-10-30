from typing import List, Dict, Any
import weaviate.classes as wvc
# =============================================================
# 1. Document – NO VECTOR, NO INDEX
# =============================================================
DOCUMENT_DEFINITION =  {
    "name": "Document",
    "description": "Metadata of an uploaded document (no vector)",
    "properties": [
        wvc.config.Property(
            name="internal_id",
            data_type=wvc.config.DataType.TEXT,
            index_filterable=True,
            index_searchable=True
        ),
        wvc.config.Property(
            name="document_id",
            data_type=wvc.config.DataType.TEXT,
            index_filterable=True,
            index_searchable=False
        ),
        wvc.config.Property(
            name="organization_id",
            data_type=wvc.config.DataType.TEXT,
            index_filterable=True,
            index_searchable=False
        ),
        wvc.config.Property(
            name="file_name",
            data_type=wvc.config.DataType.TEXT
        ),
        wvc.config.Property(
            name="file_type",
            data_type=wvc.config.DataType.TEXT
        ),
        wvc.config.Property(
            name="file_url",
            data_type=wvc.config.DataType.TEXT
        ),
        wvc.config.Property(
            name="page_count",
            data_type=wvc.config.DataType.INT
        ),
        wvc.config.Property(
            name="created_at",
            data_type=wvc.config.DataType.DATE
        )
    ],
    #"vector_config": wvc.config.Configure.Vectorizer.none(),
}

# =============================================================
# 2. Content – HAS VECTOR (from text)
# =============================================================

CONTENT_DEFINITION = {
    "name": "Content",
    "description": "Extracted page/chunk with vector embedding",
    "properties": [
        wvc.config.Property(
            name="content_id",
            data_type=wvc.config.DataType.TEXT,
            index_filterable=True
        ),
        wvc.config.Property(
            name="document_id",
            data_type=wvc.config.DataType.TEXT,
            index_filterable=True
        ),
        wvc.config.Property(
            name="text",
            data_type=wvc.config.DataType.TEXT
        ),
        wvc.config.Property(
            name="pagenum",
            data_type=wvc.config.DataType.INT
        ),
        wvc.config.Property(
            name="content_type",
            data_type=wvc.config.DataType.TEXT
        ),
        wvc.config.Property(
            name="image_url",
            data_type=wvc.config.DataType.TEXT
        ),
        wvc.config.Property(
            name="created_at",
            data_type=wvc.config.DataType.DATE
        ),
        # wvc.config.Property(
        #     name="hasDocument",
        #     data_type=wvc.config.DataType.OBJECT,
        #     description="Back-reference to the parent document"
        # ),
    ],
    "vector_config": wvc.config.Configure.Vectors.text2vec_huggingface(
        name="miniLM",
        model="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
        source_properties=["text"],
        vectorize_collection_name=False,
        wait_for_model=True
    )
}

# =============================================================
# Helper
# =============================================================
def weaviate_schema_classes() -> List[Dict[str, Any]]:
    return [DOCUMENT_DEFINITION, CONTENT_DEFINITION]