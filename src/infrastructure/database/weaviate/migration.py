import logging

import weaviate

from .definitions import weaviate_schema_classes


def ensure_schema(client: weaviate.WeaviateClient) -> None:
    """
    Idempotently creates the Page and IngestionJob collections.
    """
    existing = {c for c in client.collections.list_all()}
    # for name in existing:
    #     client.collections.delete(name)
    classes_to_create = weaviate_schema_classes()
    for cls in classes_to_create:
        name = cls["name"]
        if name in existing:
            # client.collections.delete(name)
            logging.info("Class %s already exists – skipping", name)
            continue

        try:
            client.collections.create(**cls)
            logging.info("Created class: %s", name)
        except weaviate.exceptions.UnexpectedStatusCodeException as e:
            if e.status_code == 422:
                logging.info("Class %s already created (race condition)", name, e)
            else:
                logging.exception("Failed to create class %s", name)
                raise

    # Warm up the vectorizer model (triggers download if missing)
    if "Page" not in existing:
        logging.info("Warming up the Hugging Face vectorizer model...")
        try:
            client.collections.get("Page")
        except Exception as e:
            logging.warning("Could not warm up model: %s", e)
