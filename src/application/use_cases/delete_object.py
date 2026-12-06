from src.application.dtos import DeleteObjectResponse
from src.domain.exception import OrganizationNotFound
from src.domain.port.object_repository import ObjectRepository
from src.domain.port.organization_repository import OrganizationRepository
from src.domain.port.vector_repository import VectorRepository


class DeleteObject:
    def __init__(
        self,
        object_repo: ObjectRepository,
        organization_repo: OrganizationRepository,
        vector_repo: VectorRepository,
    ):
        self.object_repo = object_repo
        self.organization_repo = organization_repo
        self.vector_repo = vector_repo

    def delete(self, organization_id: str, object_id: str) -> DeleteObjectResponse:
        if not self.organization_repo.exists(organization_id):
            raise OrganizationNotFound(organization_id)

        self.vector_repo.delete_by_parent_id(parent_id=object_id, organization_id=organization_id)
        self.object_repo.delete(object_id=object_id, organization_id=organization_id)

        return DeleteObjectResponse(
            status="deleted", object_id=object_id, organization_id=organization_id
        )
