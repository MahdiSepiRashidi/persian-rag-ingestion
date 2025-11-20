from google import genai
import dotenv
import os
import json
import re


dotenv.load_dotenv()
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

my_file = client.files.upload(file=r"pocs\multimodal_parsers\gemma-parser\page_1.png")
question = "سلام. تولید ناخالصی دانمارک چقدر است؟"

response = client.models.generate_content(
    model="gemma-3-27b-it",
    contents=[
        my_file,
        """You are an expert Analyzer of image that contains information such as text, charts, tables, and images.
        focus to understand numbers in the table accurately. convert every digit accurately.
        the texts and numbers are in farsi so focus to understand them accurately.
first accurately convert the image and table contents into text then answer the question using that text.Only answer the question and do not include any other text. the answer should be in farsi. QUESTION: {question}
""".format(question=question)
    ],
)

resp = response.text.replace("\u200c", " ")

with open("pocs/multimodal_parsers/gemma-parser/page_1.txt", "w", encoding="utf-8") as f:
    print(resp, file=f)