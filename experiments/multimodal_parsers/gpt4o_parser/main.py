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

prompt = """You are an expert Analyzer of image that contains information such as text, charts, tables, and images.
first accurately convert the image into text then answer the question using that text.

"""

question = "سلام. تولید ناخالصی دانمارک چقدر است؟"

response = openai.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": f"{prompt}"},
        {"role": "user", "content": [
            {"type": "text", "text": f"Output: find the relevant answer from the converted text to the questiond.\nQuestion: {question} "},
            {"type": "image_url", "image_url": {
            "url": f"data:image/jpeg;base64,{img_b64}"}
            }
        ]}
    ]
)

markdown_output = response.choices[0].message.content
print(markdown_output)