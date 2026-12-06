from enum import Enum


class ObjectType(Enum):
    PDF = "application/pdf"
    DOCX = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    EXCEL = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    CSV = "text/csv"
    PNG = "image/png"
    JPG = "image/jpeg"
    JPEG = "image/jpeg"
