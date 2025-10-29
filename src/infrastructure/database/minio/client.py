from minio import Minio
from .defenitions import get_minio_config

def get_minio_client() -> Minio:
    config = get_minio_config()
    return Minio(**config.model_dump())
    