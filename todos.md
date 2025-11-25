1. webhook flow for loading ingesting the document
2. test failed flow in 
3. fix the error of hybrid search in weaviate
weaviate.exceptions.WeaviateQueryError: Query call with protocol GRPC search failed with message searcher: hybrid: extend: extend rerank: client rank: send POST request: Post "https://api.cohere.ai/v1/rerank": EOF.

4. make both weaviate vectorizer and semantic chunker vectorizer to be local. now one uses api and the other uses locally loaded model
5. user should get error if a file other that pdf, docx, xlsx, csv, png, jpg, jpeg is uploaded
6. do not ingest a document if it is already ingested
7. change the architecture to producer-consumer