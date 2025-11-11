import pytest
from datetime import datetime
from src.domain.entity.page import Page
from src.domain.value_object.object_type import ObjectType

@pytest.fixture(scope="module")
def sample_contents():
    return [
        Page(internal_id='1', document_id='doc1', summary='این یک متن نمونه درباره هوش مصنوعی است که به بررسی تکنولوژی‌های نوین می‌پردازد.', pagenum=1, file_type=ObjectType.PDF, page_bytes=None, created_at=datetime.now()),
        Page(internal_id='2', document_id='doc2', summary='این متن درباره تاریخچه ایران و فرهنگ غنی آن در طول قرن‌ها می‌باشد.', pagenum=2, file_type=ObjectType.PDF, page_bytes=None, created_at=datetime.now()),
        Page(internal_id='3', document_id='doc3', summary='این متن به بررسی تغییرات اقلیمی و تاثیرات آن بر محیط زیست می‌پردازد.', pagenum=3, file_type=ObjectType.PDF, page_bytes=None, created_at=datetime.now())
    ]


def test_create_and_get_by_id_and_delete(weaviate_vector_page_repository, sample_contents):
    content_ids = []
    for content in sample_contents:
        content_id = weaviate_vector_page_repository.create(content)
        content_ids.append(content_id)
    for content_id in content_ids:
        assert weaviate_vector_page_repository.get_by_id(content_id) is not None
    for content_id in content_ids:
        weaviate_vector_page_repository.delete(content_id)
        retrieved_content = weaviate_vector_page_repository.get_by_id(content_id)
        assert retrieved_content is None

    



def test_get_by_query(weaviate_vector_page_repository, sample_contents):
    for content in sample_contents:
        content_id = weaviate_vector_page_repository.create(content)
    results = weaviate_vector_page_repository.get_by_query('هوش مصنوعی')
    assert results[0].properties["internal_id"] == "1"
    results = weaviate_vector_page_repository.get_by_query(" تغییرات اقلیمی محیط زیست")
    assert results[0].properties["internal_id"] == "3"