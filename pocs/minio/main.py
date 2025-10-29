from minio import Minio
from minio.error import S3Error
import os
from datetime import timedelta

# MinIO config
client = Minio(
    "localhost:9000",
    access_key="admin",
    secret_key="SuperSecret123!",
    secure=False
)

bucket_name = "demo-bucket"
file_path = r"pocs\minio\example.pdf"
object_name = "example.pdf"

try:
    # 1. Ensure bucket exists
    if not client.bucket_exists(bucket_name):
        client.make_bucket(bucket_name)
        print(f"Bucket '{bucket_name}' created")
    else:
        print(f"Bucket '{bucket_name}' already exists")

    # 2. Upload a file

    client.fput_object(
        bucket_name,
        object_name,
        file_path,
        content_type="application/pdf"   # <-- tell MinIO it's a PDF
    )
    print(f"Uploaded '{file_path}' → s3://{bucket_name}/{object_name}")

    # (optional) clean up local file
    # os.remove(pdf_path)

    # 3. List objects
    print("\nObjects in bucket:")
    objects = client.list_objects(bucket_name)
    for obj in objects:
        print(f" - {obj.object_name} ({obj.size} bytes)")

    # 4. Download
    client.fget_object(bucket_name, object_name, "downloaded.pdf")
    print("Downloaded to 'downloaded.pdf'")

    # 5. Generate presigned URL
    url = client.presigned_get_object(bucket_name, object_name)
    print(f"\nPresigned URL (1 hour): {url}")

except S3Error as err:
    print("Error:", err)