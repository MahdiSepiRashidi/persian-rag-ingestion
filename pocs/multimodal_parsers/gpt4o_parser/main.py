import openai
import os
import dotenv
import base64

dotenv.load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

# Load image
image_path = r"pocs\multimodal_parsers\gpt4o_parser\example_1.jpeg"
with open(image_path, "rb") as f:
    img_bytes = f.read()
img_b64 = base64.b64encode(img_bytes).decode("utf-8")

prompt = """You are an expert OCR system with Farsi support.
Your task is to extract structured entities from the input image.
Entities: [Title, Subtitle, Text, Image, Table]
Output: markdown format with bounding boxes as shown in the example.
"""

response = openai.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "You are an expert in converting images of documents into structured markdown."},
        {"role": "user", "content": [
            {"type": "text", "text": prompt},
            {"type": "image_url", "image_url": {
            "url": f"data:image/jpeg;base64,{img_b64}"}
            }
        ]}
    ]
)

markdown_output = response.choices[0].message.content
print(markdown_output)