from src.domain.entity.ingestion_job import IngestionJob
from src.domain.port.ingestion_job_repository import IngestionJobRepository
from src.domain.value_object.ingestion_job_status import IngestionJobStatus
from weaviate import WeaviateClient
from weaviate.classes.query import Filter


class WeaviateIngestionJobRepository(IngestionJobRepository):
    def __init__(self, client: WeaviateClient, collection_name: str = "IngestionJob"):
        self.client = client
        self.base_collection = self.client.collections.get(collection_name)

    def create(
        self,
        object_id: str,
        status: IngestionJobStatus = IngestionJobStatus.LISTED,
        message: str = None,
    ) -> IngestionJob:
        job = IngestionJob(object_id=object_id, status=status, message=message)
        self.base_collection.data.insert(job.model_dump(exclude="job_id"), uuid=job.job_id)
        return job

    def get(self, job_id: str) -> IngestionJob:
        result = self.base_collection.query.fetch_object_by_id(job_id)
        if result is None:
            raise KeyError(f"Ingestion job {job_id} not found")
        return IngestionJob(
            job_id=result.uuid,
            object_id=result.properties["object_id"],
            status=result.properties["status"],
            message=result.properties.get("message"),
        )

    def update(self, job_id: str, status: IngestionJobStatus, message: str = None):
        self.base_collection.data.update(
            uuid=job_id,
            properties={"status": status.value, "message": message},
        )

    def fail_all_in_progress(self):
        in_progress_list = self.base_collection.query.fetch_objects(
            filters=Filter.by_property("status").equal(IngestionJobStatus.IN_PROGRESS.value)
        )
        for job in in_progress_list.objects:
            self.base_collection.data.update(
                uuid=job.uuid,
                properties={
                    "status": IngestionJobStatus.FAILED.value,
                    "message": "failed due to application crash",
                },
            )
