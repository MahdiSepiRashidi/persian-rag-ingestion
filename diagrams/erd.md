erDiagram
    %% --- Entities ---



    Document {
        string internal_id PK "Weaviate's internal UUID"
        string document_id "Business Logic ID"
        string organization_id FK "Links to Organization"
        string file_name "e.g., 'report.pdf'"
        string file_url "Link to original file storage"
        string type "Metadata-Only (No Vector)"
    }

    Content {
        string content_id PK "Weaviate's internal UUID"
        string document_id FK "Filterable logical link"
        text text "Vectorized text chunk"
        int pagenum "Page number of chunk"
        string object_ref "reference to object"
        string type "Vectorized Chunk"
    }

    %% --- Relationships ---

    Document ||--o{ Content : "hasDocument"
    Content ||--o{ Object : "hasObject"
    
# visualize in https://mermaid.live/