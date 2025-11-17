from src.domain.port.object_repository import ObjectRepository
from src.domain.port.organization_repository import OrganizationRepository
from src.application.dtos import UploadObjectDTO
from src.domain.dtos import PersistObjectDTO
from src.application.dtos import UploadObjectResponse
from src.domain.entity.document import Document

class UploadObject:
    def __init__(self, 
    object_repo: ObjectRepository,
    organization_repo: OrganizationRepository):
        self.object_repo = object_repo
        self.organization_repo = organization_repo

    def upload(self, upload_dto: UploadObjectDTO) -> UploadObjectResponse:
        document = Document(**upload_dto.model_dump())
        persist_object_dto = PersistObjectDTO(**document.model_dump())
        self.organization_repo.add_organization(persist_object_dto.organization_id)
        object_id = self.object_repo.create(persist_object_dto)
        presigned_url = self.object_repo.get_presigned_url(persist_object_dto.organization_id, object_id)
        return UploadObjectResponse(status="uploaded", object_id=object_id, organization_id=persist_object_dto.organization_id, object_name=persist_object_dto.object_name, presigned_url=presigned_url)