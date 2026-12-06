import pytest

from src.domain.value_object.object_type import ObjectType
from src.infrastructure.factory import page_service_factory


class FakeService:
    pass


@pytest.fixture
def fake_services(monkeypatch):
    service = FakeService()
    monkeypatch.setattr(page_service_factory, "PDF_PAGE_SERVICE", service)
    monkeypatch.setattr(page_service_factory, "DOCX_PAGE_SERVICE", service)
    monkeypatch.setattr(page_service_factory, "IMAGE_PAGE_SERVICE", service)
    monkeypatch.setattr(page_service_factory, "EXCEL_PAGE_SERVICE", service)
    return service


def test_create_returns_cached_service_for_supported_types(fake_services):
    factory = page_service_factory.PageServiceFactoryImpl()

    for object_type in [
        ObjectType.PDF,
        ObjectType.DOCX,
        ObjectType.PNG,
        ObjectType.JPG,
        ObjectType.JPEG,
        ObjectType.EXCEL,
    ]:
        assert factory.create(object_type) is fake_services


def test_create_raises_for_unsupported_type():
    factory = page_service_factory.PageServiceFactoryImpl()

    with pytest.raises(ValueError, match="Unsupported file type"):
        factory.create(ObjectType.CSV)
