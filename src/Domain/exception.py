class OrganizationNotFound(Exception):
    def __init__(self, organization_id: str):
        self.organization_id = organization_id
        super().__init__(f"Organization {organization_id} not found")

class DocumentIngestionFailed(Exception):
    def __init__(self, document_name: str):
        self.document_name = document_name
        super().__init__(f"Document {document_name} ingestion failed")

class PageSummarizationFailed(Exception):
    def __init__(self, page_id: str):
        self.page_id = page_id
        super().__init__(f"Page {page_id} summarization failed")    
