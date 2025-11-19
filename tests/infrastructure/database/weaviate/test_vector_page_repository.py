import pytest
from datetime import datetime
from src.domain.entity.page import Page
from src.domain.value_object.object_type import ObjectType
from src.infrastructure.database.weaviate.weaviate_vector_page_repository import WeaviateVectorPageRepository

@pytest.fixture(scope="module")
def sample_contents():
    return [
        Page(document_id='doc1', summary='این یک متن نمونه درباره هوش مصنوعی است که به بررسی تکنولوژی‌های نوین می‌پردازد.',text='این یک متن نمونه درباره هوش مصنوعی است که به بررسی تکنولوژی‌های نوین می‌پردازد.', pagenum=1, object_type=ObjectType.PDF, data=None, created_at=datetime.now()),
        Page(document_id='doc2', summary='این متن درباره تاریخچه ایران و فرهنگ غنی آن در طول قرن‌ها می‌باشد.',text='این متن درباره تاریخچه ایران و فرهنگ غنی آن در طول قرن‌ها می‌باشد.', pagenum=2, object_type=ObjectType.PDF, data=None, created_at=datetime.now()),
        Page(document_id='doc3', summary='این متن به بررسی تغییرات اقلیمی و تاثیرات آن بر محیط زیست می‌پردازد.',text='این متن به بررسی تغییرات اقلیمی و تاثیرات آن بر محیط زیست می‌پردازد.', pagenum=3, object_type=ObjectType.PDF, data=None, created_at=datetime.now())
    ]


def test_create_and_get_by_id_and_delete(weaviate_vector_page_repository: WeaviateVectorPageRepository, sample_contents):
    content_ids = []
    for content in sample_contents:
        content_id = weaviate_vector_page_repository.create(content, "1")
        content_ids.append(content_id)
    for content_id in content_ids:
        assert weaviate_vector_page_repository.get_by_id(content_id, "1") is not None
    for content_id in content_ids:
        weaviate_vector_page_repository.delete(content_id, "1")
        retrieved_content = weaviate_vector_page_repository.get_by_id(content_id, "1")
        assert retrieved_content is None

    



def test_get_by_query(weaviate_vector_page_repository: WeaviateVectorPageRepository, sample_contents):
    for content in sample_contents:
        content_id = weaviate_vector_page_repository.create(content, "1")
    results = weaviate_vector_page_repository.get_by_query("1", 'هوش مصنوعی')
    assert results[0].object_id == sample_contents[0].object_id
    results = weaviate_vector_page_repository.get_by_query("1", " تغییرات اقلیمی محیط زیست")
    assert results[0].object_id == sample_contents[2].object_id

    for content in sample_contents:
        weaviate_vector_page_repository.delete(content.object_id, "1")
        retrieved_content = weaviate_vector_page_repository.get_by_id(content.object_id, "1")
        assert retrieved_content is None