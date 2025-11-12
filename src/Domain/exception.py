class OrganizationNotFound(Exception):
    def __init__(self, organization_id: str):
        super().__init__(f"Organization {organization_id} not found")

class DocumentIngestionFailed(Exception):
    def __init__(self, document_name: str):
        super().__init__(f"Document {document_name} ingestion failed")

class PageSummarizationFailed(Exception):
    def __init__(self, page_id: str):
        self.page_id = page_id
        super().__init__(f"Page {page_id} summarization failed")    

class ObjectNotFound(Exception):
    def __init__(self, organization_id: str, id: str):
        super().__init__(f"Object from organization: {organization_id} and id: {id} not found")
