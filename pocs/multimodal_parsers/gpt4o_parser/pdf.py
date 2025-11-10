import openai
import os
import dotenv
import base64

dotenv.load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

pdf_path = r"pocs\multimodal_parsers\gpt4o_parser\example_1.pdf"
with open(pdf_path, "rb") as f:
    pdf_bytes = f.read()
pdf_b64 = base64.b64encode(pdf_bytes).decode("utf‑8")

prompt = "You are an expert Analyzer of documents. Your task is to answer user questions by analyzing the document."

question = "سلام. تولید ناخالصی امریکا چقدر است؟"

response = openai.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": prompt},
        {"role": "user", "content": [
            {
                "type": "file",
                "file": {
                    "filename": os.path.basename(pdf_path),
                    "file_data": f"data:application/pdf;base64,{pdf_b64}"
                }
            },
            {
                "type": "text",
                "text": question
            }
        ]}
    ]
)

print(response.choices[0].message.content)
