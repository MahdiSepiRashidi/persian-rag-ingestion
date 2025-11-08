import sys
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

def set_logger():

    # Get the root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)

    # Remove all existing handlers (if any)
    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))
    root_logger.addHandler(console_handler)

    # Test
    logging.info("logger set successfully...")



if __name__ == "__main__":
    set_logger()

    app = FastAPI()
    app.include_router(upload.router)
    app.include_router(retrieve.router)

    dotenv.load_dotenv()

    try:
        client = get_weaviate_client()
        ensure_schema(client)
        logging.info("Weaviate initialized successfully")
        
        
    except Exception as e:
        logging.error(f"Failed to initialize Weaviate: {e}")
        exit(1)
    try:
        minio_client = get_minio_client()
        logging.info("Minio initialized successfully")
    except Exception as e:
        logging.error(f"Failed to initialize Minio: {e}")
        exit(1)
    try:
        run(app, host="0.0.0.0", port=8000)
    except Exception as e:
        logging.error(f"Server error: {e}")