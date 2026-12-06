import logging

from minio import Minio

from .defenitions import get_minio_config

MINIO_CLIENT = None


def get_minio_client() -> Minio:
    global MINIO_CLIENT
    if MINIO_CLIENT is not None:
        return MINIO_CLIENT
    config = get_minio_config()
    MINIO_CLIENT = Minio(**config.model_dump())
    logging.info("Minio client created...")
    return MINIO_CLIENT
