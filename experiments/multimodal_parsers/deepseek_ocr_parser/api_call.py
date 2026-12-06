from gradio_client import Client, handle_file
IMAGE_PATH = r"pocs\paddleocr_parser\page_1.png"

client = Client("merterbak/DeepSeek-OCR-Demo")
result = client.predict(
	file_path=None,
	mode="Large",
	task="📋 Markdown",
    custom_prompt=None,
	api_name="/run",
    image=handle_file(IMAGE_PATH))
print(result)