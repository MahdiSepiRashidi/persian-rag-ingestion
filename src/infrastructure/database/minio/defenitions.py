from __future__ import annotations
from pydantic import BaseModel
import os
# ----------------------------------------------------------------------
# Pydantic-style settings (you can also keep them in config/settings.py)
# ----------------------------------------------------------------------
class MinioConfig(BaseModel):
    endpoint: str
    access_key: str
    secret_key: str
    secure: bool = False

def get_minio_config():
    MINIO_ENDPOINT = os.getenv("MINIO_HOST") + ":" + os.getenv("MINIO_PORT")
    return MinioConfig(
        endpoint=MINIO_ENDPOINT,
        access_key=os.getenv("MINIO_ROOT_USER"),
        secret_key=os.getenv("MINIO_ROOT_PASSWORD"),
        secure=False
    )