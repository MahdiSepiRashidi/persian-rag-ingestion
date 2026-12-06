from enum import Enum

from pydantic import BaseModel


class BaseDomainModel(BaseModel):
    """Custom base class that converts Enums to values on dump but keeps type internally."""

    def model_dump(self, **kwargs):
        data = super().model_dump(**kwargs)
        for k, v in data.items():
            if isinstance(v, Enum):
                data[k] = v.value
        return data
