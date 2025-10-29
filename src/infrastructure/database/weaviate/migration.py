import logging
import weaviate
from .definitions import weaviate_schema_classes


log = logging.getLogger(__name__)

def ensure_schema(client: weaviate.WeaviateClient) -> None:
    """
    Idempotently creates Document and Content classes.
    """
    existing = {c for c in client.collections.list_all()}
    classes_to_create = weaviate_schema_classes()
    for cls in classes_to_create:
        name = cls["class"]
        if name in existing:
            #client.collections.delete(name)
            log.info("Class %s already exists – skipping", name)
            continue

        try:
            client.collections.create_from_dict(cls)
            log.info("Created class: %s", name)
        except weaviate.exceptions.UnexpectedStatusCodeException as e:
            if e.status_code == 422:
                log.info("Class %s already created (race condition)", name, e)
            else:
                log.exception("Failed to create class %s", name)
                raise

    # Warm up the vectorizer model (triggers download if missing)
    if "Content" not in existing:
        log.info("Warming up text2vec-transformers model...")
        try:
            client.collections.get("Content")
        except Exception as e:
            log.warning("Could not warm up model: %s", e)