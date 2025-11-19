from enum import Enum

class ObjectType(Enum):
    PDF = "application/pdf"
    DOCX = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    XLSX = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    CSV = "text/csv"
    PNG = "image/png"
    JPG = "image/jpeg"
    JPEG = "image/jpeg"