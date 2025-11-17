from src.domain.port.vector_repository import VectorRepository
from src.domain.entity.page import Page
from weaviate import WeaviateClient
from typing import List
from weaviate.classes.query import Rerank

class WeaviateVectorPageRepository(VectorRepository):
    def __init__(self, client: WeaviateClient, collection_name: str = "Page"):
        self.client = client
        self.base_collection = self.client.collections.get(collection_name)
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
        obj_id = tenant_col.data.insert(properties=props, uuid=page.object_id)
        return obj_id

    def create_all(self, page_list: List[Page], organization_id: str):
        tenant_col = self._get_tenant_collection(organization_id)
        for page in page_list:
            props = page.model_dump(exclude="data")
            tenant_col.data.insert(properties=props, uuid=page.object_id)

    def get_by_id(self, page_id: str, organization_id: str):
        tenant_col = self._get_tenant_collection(organization_id)
        return tenant_col.query.fetch_object_by_id(page_id)

    def get_by_query(self, organization_id: str, query: str) -> List[Page]:
        tenant_col = self._get_tenant_collection(organization_id)
        result = tenant_col.query.near_text(query=query, limit=25,
        rerank=Rerank(
        prop="summary", query=query)).objects
        page_list = []
        for page in result:
            page_list.append(Page(object_id=str(page.uuid),summary=page.properties["summary"], data=None
                             ,document_id=page.properties["document_id"], pagenum=page.properties["pagenum"], object_type=page.properties["object_type"], status=page.properties["status"]))

        return page_list

    def update(self, page: Page, organization_id: str):
        tenant_col = self._get_tenant_collection(organization_id)
        props = page.model_dump(exclude="data")
        # insert or update logic depending on ID
        tenant_col.data.update_by_id(page.object_id, properties=props)

    def delete(self, page_id: str, organization_id: str):
        tenant_col = self._get_tenant_collection(organization_id)
        tenant_col.data.delete_by_id(page_id)
