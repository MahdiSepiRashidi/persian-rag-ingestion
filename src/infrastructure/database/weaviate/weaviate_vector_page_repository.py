import time
from typing import List

from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings

from src.domain.entity.page import Page
from src.domain.port.vector_repository import VectorRepository
from weaviate import WeaviateClient
from weaviate.classes.query import Filter, Rerank


class WeaviateVectorPageRepository(VectorRepository):
    def __init__(self, client: WeaviateClient, collection_name: str = "Page"):
        self.client = client
        self.base_collection = self.client.collections.get(collection_name)

        hf_model_name = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

        # You can configure device/encoding arguments here
        hf_embeddings = HuggingFaceEmbeddings(
            model_name=hf_model_name,
            model_kwargs={"device": "cpu"},  # Use 'cuda' if you have a compatible GPU
            encode_kwargs={"normalize_embeddings": True},  # Recommended for vector similarity
        )

        # 2. Initialize the Semantic Chunker with the Hugging Face object
        # The SemanticChunker will call hf_embeddings.embed_documents() internally.
        self.text_splitter = SemanticChunker(
            embeddings=hf_embeddings,
            min_chunk_size=200,
            breakpoint_threshold_amount=75,
        )
        # Note: assume collection already created with multi-tenancy enabled.

    def _get_tenant_collection(self, organization_id: str):
        # derive tenant name from org id
        tenant_name = f"org_{organization_id}"
        # # ensure tenant exists (optional if auto-tenant creation enabled)
        # tenants = self.base_collection.tenants.get()
        # if tenant_name not in tenants.keys():
        #     self.base_collection.tenants.create(tenant_name)
        # # return a collection object scoped to this tenant
        return self.base_collection.with_tenant(tenant_name)

    def create(self, page: Page, organization_id: str):
        tenant_col = self._get_tenant_collection(organization_id)
        props = page.model_dump(exclude="data")
        chunks = self.text_splitter.split_text(page.text)
        for chunk in chunks:
            props["text"] = chunk
            obj_id = tenant_col.data.insert(properties=props)
        return obj_id

    def create_all(self, page_list: List[Page], organization_id: str):
        tenant_col = self._get_tenant_collection(organization_id)
        for page in page_list:
            props = page.model_dump(exclude="data")
            chunks = self.text_splitter.split_text(page.text)
            for chunk in chunks:
                props["text"] = chunk
                retries = 3
                backoff = 1.0
                for i in range(retries):
                    try:
                        tenant_col.data.insert(properties=props)
                        break
                    except Exception:
                        if i == retries - 1:
                            raise
                        sleep_time = backoff * (2**i)
                        print(f"Retrying in {sleep_time} seconds...")
                        time.sleep(sleep_time)

    def get_by_id(self, page_id: str, organization_id: str):
        tenant_col = self._get_tenant_collection(organization_id)
        return tenant_col.query.fetch_object_by_id(page_id)

    def get_by_query(self, organization_id: str, query: str) -> List[Page]:
        tenant_col = self._get_tenant_collection(organization_id)
        result = tenant_col.query.hybrid(
            query=query, limit=25, alpha=0.5, rerank=Rerank(prop="text", query=query)
        ).objects
        page_list = []
        for page in result:
            page_list.append(
                Page(
                    object_id=str(page.properties["object_id"]),
                    text=page.properties["text"],
                    data=None,
                    document_id=page.properties["document_id"],
                    pagenum=page.properties["pagenum"],
                    object_type=page.properties["object_type"],
                    status=page.properties["status"],
                )
            )

        return page_list[:3]

    def update(self, page: Page, organization_id: str):
        tenant_col = self._get_tenant_collection(organization_id)
        props = page.model_dump(exclude="data")
        # insert or update logic depending on ID
        tenant_col.data.update(uuid=page.object_id, properties=props)

    def delete(self, page_id: str, organization_id: str):
        tenant_col = self._get_tenant_collection(organization_id)
        tenant_col.data.delete_by_id(page_id)

    def delete_by_parent_id(self, parent_id: str, organization_id: str):
        tenant_col = self._get_tenant_collection(organization_id)
        where_filter = Filter.by_property("document_id").equal(parent_id)
        tenant_col.data.delete_many(where=where_filter)
