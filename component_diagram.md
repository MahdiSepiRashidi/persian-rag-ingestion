# Component Diagram

```plantuml
@startuml
skinparam componentStyle rectangle
skinparam backgroundColor white
skinparam component {
    BackgroundColor<<presentation>> #e1f5ff
    BackgroundColor<<application>> #fff4e1
    BackgroundColor<<domain>> #f0ffe1
    BorderColor #333333
}

package "Presentation Layer" <<presentation>> {
    [Upload Router] as UploadRouter
    [Retrieve Router] as RetrieveRouter
}

package "Application Layer" <<application>> {
    [IngestDocument Use Case] as IngestDocumentUC
    [RetrieveContent Use Case] as RetrieveContentUC
    [DTOs] as DTOs
}

package "Domain Layer" <<domain>> {
    package "Entities" {
        [Document] as Document
        [Content] as Content
    }
    
    package "Services" {
        [IngestionService] as IngestionService
    }
    
    package "Factories" {
        [IngestionServiceFactory] as IngestionServiceFactory
    }
    
    package "Ports" {
        [DocumentRepository] as DocumentRepo
        [VectorContentRepository] as VectorContentRepo
        [ObjectContentRepository] as ObjectContentRepo
        [OrganizationRepository] as OrganizationRepo
    }
    
    package "Value Objects" {
        [ContentType] as ContentType
    }
}

UploadRouter --> IngestDocumentUC
UploadRouter --> DTOs
RetrieveRouter --> RetrieveContentUC
RetrieveRouter --> DTOs

IngestDocumentUC --> Document
IngestDocumentUC --> IngestionServiceFactory
IngestDocumentUC --> DocumentRepo
IngestDocumentUC --> ObjectContentRepo
IngestDocumentUC --> VectorContentRepo

RetrieveContentUC --> VectorContentRepo
RetrieveContentUC --> Content

Document --> IngestionService
IngestionServiceFactory --> IngestionService

@enduml
```
