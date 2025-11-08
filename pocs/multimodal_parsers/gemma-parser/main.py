from google import genai
import dotenv
import os
import json
import re

dotenv.load_dotenv()
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

my_file = client.files.upload(file=r"pocs/multimodal_parsers/gemma-parser/page_1.png")

response = client.models.generate_content(
    model="gemma-3-27b-it",
    contents=[
        my_file,
        """You are an expert ocr system with the ability to do entity recognition.
your input is a document containing mixed entities with farsi language.
entities can be one of these : [Title, Subtitle, Text, Image, Table]
an example of a desired output for a page is this :

<|ref|>sub_title<|/ref|><|det|>[[759, 88, 960, 111]]<|/det|>
## مفهوم کلی مدل دنیسون 

<|ref|>sub_title<|/ref|><|det|>[[568, 132, 968, 155]]<|/det|>
### ماموریت: تعریف جهتی بامعنی و بلندمدت برای سازمان. 

<|ref|>text<|/ref|><|det|>[[537, 170, 968, 213]]<|/det|>
ماموریت نشانگر تمرکز بر محیط بیرون و در عین حال راسخ بودن سازمان است. 

<|ref|>text<|/ref|><|det|>[[866, 228, 963, 248]]<|/det|>
زیرمعیارها: 

<|ref|>Image<|/ref|><|det|>[[537, 257, 968, 321]]<|/det|>


the numbers presented in the [[]] are refering to the bounding box of the entity on the input.

Here is the input. please convert it to the proposed output"""
    ],
)

resp = response.text.replace("\u200c", " ")

with open("pocs/multimodal_parsers/gemma-parser/page_1.txt", "w", encoding="utf-8") as f:
    print(resp, file=f)