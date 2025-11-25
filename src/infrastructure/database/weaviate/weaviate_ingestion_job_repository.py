from src.domain.value_object.ingestion_job_status import IngestionJobStatus
from src.domain.entity.ingestion_job import IngestionJob
from src.domain.port.ingestion_job_repository import IngestionJobRepository
from weaviate import WeaviateClient

class WeaviateIngestionJobRepository(IngestionJobRepository):
    def __init__(self, client: WeaviateClient, collection_name: str = "IngestionJob"):
        self.client = client
        self.base_collection = self.client.collections.get(collection_name)

    def create(self, object_id:str) -> IngestionJob:
        job = IngestionJob(object_id=object_id)
        self.base_collection.data.insert(job.model_dump(exclude="job_id"),uuid=job.job_id)
        return job


    def get(self, job_id:str) -> IngestionJob:  
        result = self.base_collection.query.fetch_object_by_id(job_id)
        job = IngestionJob(job_id=result.uuid,
        object_id=result.properties["object_id"],
        status=result.properties["status"],
        message=result.properties["message"])
        return job


    def update(self, job_id:str, status: IngestionJobStatus, message:str=None):
        self.base_collection.data.update(job_id, properties={"status": status.value, "message": message})