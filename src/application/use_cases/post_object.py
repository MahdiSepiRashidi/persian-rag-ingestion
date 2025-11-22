from src.domain.port.object_repository import ObjectRepository
from src.domain.port.organization_repository import OrganizationRepository
from src.application.dtos import PostObjectResponse
from src.domain.entity.object import Object
from src.domain.exception import OrganizationNotFound

class PostObject:
    def __init__(self, 
    object_repo: ObjectRepository,
    organization_repo: OrganizationRepository):
        self.object_repo = object_repo
        self.organization_repo = organization_repo

    def post(self, object: Object) -> PostObjectResponse:
        self.organization_repo.add(object.organization_id)

        object_id = self.object_repo.create(object)
        presigned_url = self.object_repo.get_presigned_url(object.organization_id, object_id)

        return PostObjectResponse(status="uploaded", 
        object_id=object_id, 
        organization_id=object.organization_id, 
        object_name=object.object_name, 
        presigned_url=presigned_url)