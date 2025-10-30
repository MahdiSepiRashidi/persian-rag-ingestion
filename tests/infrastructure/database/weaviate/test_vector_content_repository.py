import pytest
from datetime import datetime
from src.domain.entity.content import Content

@pytest.fixture(scope="module")
def sample_contents():
    return [
        Content(internal_id='1', document_id='doc1', text='این یک متن نمونه درباره هوش مصنوعی است که به بررسی تکنولوژی‌های نوین می‌پردازد.', pagenum=1, content_type='text', document=None, created_at=datetime.now(), image_url=None),
        Content(internal_id='2', document_id='doc2', text='این متن درباره تاریخچه ایران و فرهنگ غنی آن در طول قرن‌ها می‌باشد.', pagenum=2, content_type='text', document=None, created_at=datetime.now(), image_url=None),
        Content(internal_id='3', document_id='doc3', text='این متن به بررسی تغییرات اقلیمی و تاثیرات آن بر محیط زیست می‌پردازد.', pagenum=3, content_type='text', document=None, created_at=datetime.now(), image_url=None)
    ]


def test_create_and_get_by_id_and_delete(weaviate_vector_content_repository, sample_contents):
    content_ids = []
    for content in sample_contents:
        content_id = weaviate_vector_content_repository.create(content)
        content_ids.append(content_id)
    for content_id in content_ids:
        assert weaviate_vector_content_repository.get_by_id(content_id) is not None
    for content_id in content_ids:
        weaviate_vector_content_repository.delete(content_id)
        retrieved_content = weaviate_vector_content_repository.get_by_id(content_id)
        assert retrieved_content is None

    



def test_get_by_query(weaviate_vector_content_repository, sample_contents):
    for content in sample_contents:
        content_id = weaviate_vector_content_repository.create(content)
    results = weaviate_vector_content_repository.get_by_query('هوش مصنوعی')
    assert results[0].properties["internal_id"] == "1"
    results = weaviate_vector_content_repository.get_by_query(" تغییرات اقلیمی محیط زیست")
    assert results[0].properties["internal_id"] == "3"


def test_delete(weaviate_vector_content_repository, sample_contents):
    for content in sample_contents:
        weaviate_vector_content_repository.delete(content.internal_id)
        retrieved_content = weaviate_vector_content_repository.get_by_id(content.internal_id)
        assert retrieved_content is None