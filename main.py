from fastapi import FastAPI
from uvicorn import run
import logging
from src.presentation import upload
from src.presentation import retrieve
import dotenv
import logging
from src.infrastructure.database.weaviate.client import get_weaviate_client
from src.infrastructure.database.weaviate.migration import ensure_schema
from src.infrastructure.database.minio.client import get_minio_client
# from infrastructure.database.weaviate.repository.document_repository import WeaviateDocumentRepository
# from infrastructure.database.weaviate.repository.content_repository import WeaviateContentRepository

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

app = FastAPI()
app.include_router(upload.router)
app.include_router(retrieve.router)

dotenv.load_dotenv()



if __name__ == "__main__":

    try:
        client = get_weaviate_client()
        ensure_schema(client)
        log.info("Weaviate initialized successfully")
        
        
    except Exception as e:
        logging.error(f"Failed to initialize Weaviate: {e}")
        exit(1)
    try:
        minio_client = get_minio_client()
        log.info("Minio initialized successfully")
    except Exception as e:
        logging.error(f"Failed to initialize Minio: {e}")
        exit(1)
    try:
        run(app, host="0.0.0.0", port=8000)
    except Exception as e:
        logging.error(f"Server error: {e}")