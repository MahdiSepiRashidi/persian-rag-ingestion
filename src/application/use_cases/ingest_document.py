from src.domain.entity.text_chunk import TextChunk
from typing import List

from src.domain.port.document_repository import DocumentRepository
from src.domain.factory.document_preprocessor_factory import DocumentPreprocessorFactory
from dtos import UploadDocumentDTO, IngestChunkDTO
from src.domain.entity.document import Document
from src.domain.service.document_preprocessor import DocumentPreprocessor
from src.domain.service.content_extractor import ContentExtractor
from src.domain.service.vectorizer import Vectorizer


class IngestDocument:
    def __init__(self, repo: DocumentRepository, doc_preprocessor_factory: DocumentPreprocessorFactory, content_extractor: ContentExtractor, vectorizer: Vectorizer):
        self.repo = repo
        self.doc_preprocessor_factory = doc_preprocessor_factory
        self.content_extractor = content_extractor
        self.vectorizer = vectorizer


    def execute(self, upload_dto: UploadDocumentDTO) -> None:
        doc_preprocessor: DocumentPreprocessor = self.doc_preprocessor_factory(upload_dto.file_type)

        not_processed_document = Document(organization_id=upload_dto.organization_id, 
        department= upload_dto.department,
        file_type=upload_dto.file_type,
        file_content=upload_dto.file_content,
        file_name=upload_dto.file_name)

        preprocessed_document = doc_preprocessor.preprocess(not_processed_document)

        processed_document = self._extract_page_contents(preprocessed_document, self.content_extractor)

        # 2. vectorize the document
        document_chunk_list = self._vectorize_document(processed_document, self.vectorizer)
        
        # 3. Convert to IngestChunkDTO
        ingest_dtos = [
            self._to_ingest_dto(doc_chunk)
            for doc_chunk in document_chunk_list
        ]

        # 4. Save
        self.repo.add_chunks(ingest_dtos)

    def _extract_page_contents(self, document: Document, content_extractor: ContentExtractor) -> Document:
        for page in document.page_list:
            page.content_list = content_extractor.extract(page)
            page.generate_content_json()
            page.processed()
        
        document.processed()
        return document
    
    def _vectorize_document(self, document: Document, vectorizer: Vectorizer) -> List[TextChunk]:
        document_chunk_list = []
        for page in document.page_list:
            page_chunk_list = vectorizer.vectorize(page)
            document_chunk_list.extend(page_chunk_list)
        
        return document_chunk_list
    
    def _to_ingest_dto(self, chunk: TextChunk) -> IngestChunkDTO:
        return IngestChunkDTO(
            chunk_id=chunk.id.value,
            document_id=chunk.id.document_id,
            text=chunk.text,
            metadata=chunk.metadata.model_dump()
        )
