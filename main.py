import sys
import os
from fastapi import FastAPI
from uvicorn import run
import logging
from src.presentation import object
from src.presentation import answer
from src.presentation import ingest
import dotenv
import logging
from src.infrastructure.database.weaviate.migration import ensure_schema
from src.infrastructure.database.weaviate.client import get_weaviate_client
from dependencies import get_ingest_document, get_post_object, get_answer_use_case, get_ingestion_job_repo

def set_logger():

    # Get the root logger
    root_logger = logging.getLogger()
    logging_level = os.getenv("LOG_LEVEL")
    root_logger.setLevel(logging_level)

    # Remove all existing handlers (if any)
    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s'))
    root_logger.addHandler(console_handler)

    # Test
    logging.info("logger set successfully...")


if __name__ == "__main__":
    dotenv.load_dotenv()
    set_logger()
    ensure_schema(get_weaviate_client())
    get_ingest_document()
    get_post_object()
    get_answer_use_case()
    job_repo = get_ingestion_job_repo()
    job_repo.fail_all_in_progress()

    app = FastAPI()
    app.include_router(object.router)
    app.include_router(answer.router)
    app.include_router(ingest.router)

    try:
        run(app, host="0.0.0.0", port=8000)
    except Exception as e:
        logging.error(f"Server error: {e}")
