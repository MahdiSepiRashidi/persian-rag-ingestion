# infrastructure/database/weaviate/client.py
import weaviate
import time
import logging
from weaviate import WeaviateClient
import os
from weaviate.classes.config import Reconfigure
log = logging.getLogger(__name__)
WEAVIATE_CLIENT = None
def get_weaviate_client() -> WeaviateClient:
    """
    Returns a ready Weaviate client.
    Waits for Docker container to be healthy.
    """
    global WEAVIATE_CLIENT
    if WEAVIATE_CLIENT is not None:
        return WEAVIATE_CLIENT
    HUGGINGFACE_TOKEN = os.getenv("HUGGINGFACE_API_KEY")
    COHERE_TOKEN = os.getenv("COHERE_API_KEY")
    WEAVIATE_HOST = os.getenv("WEAVIATE_HOST")
    WEAVIATE_PORT = os.getenv("WEAVIATE_PORT")

    
    client = weaviate.connect_to_local(
            host=WEAVIATE_HOST,
            port=WEAVIATE_PORT,
            headers={"X-HuggingFace-Api-Key": HUGGINGFACE_TOKEN, "X-Cohere-Api-Key": COHERE_TOKEN}
        )

    log.info("Waiting for Weaviate to be ready...")
    for i in range(30):
        try:
            if client.is_ready():
                log.info("Weaviate is ready!")
                coll = client.collections.get("Page")
                coll.config.update(
                    reranker_config=Reconfigure.Reranker.cohere(
                            model="rerank-multilingual-v3.0"  # or whichever model you want
                        )
                    )
                return client
        except Exception as e:
            log.debug("Weaviate not ready yet: %s", e)
            time.sleep(2)

    raise ConnectionError("Weaviate did not become ready in time")