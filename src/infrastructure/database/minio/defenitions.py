from __future__ import annotations

import os

from pydantic import BaseModel


# ----------------------------------------------------------------------
# Pydantic-style settings (you can also keep them in config/settings.py)
# ----------------------------------------------------------------------
class MinioConfig(BaseModel):
    endpoint: str
    access_key: str
    secret_key: str
    secure: bool = False


def get_minio_config():
    MINIO_ENDPOINT = os.getenv("MINIO_HOST", "localhost") + ":" + os.getenv("MINIO_PORT", "9000")
    return MinioConfig(
        endpoint=MINIO_ENDPOINT,
        access_key=os.getenv("MINIO_ROOT_USER"),
        secret_key=os.getenv("MINIO_ROOT_PASSWORD"),
        secure=False,
    )
