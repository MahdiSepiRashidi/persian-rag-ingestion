from application.content_extractor import ContentExtractor
from domain.value_object.content.content import Content
from domain.value_object.content.header_content import HeaderContent
from domain.value_object.content.footer_content import FooterContent
from domain.value_object.content.paragraph_content import ParagraphContent
from domain.value_object.content.table_content import TableContent
from domain.value_object.content.image_content import ImageContent
from domain.value_object.content.chart_content import ChartContent
from openai import OpenAI
from typing import List
import base64
import json

class GPT4oContentAnalyzer(ContentExtractor):
    def __init__(self, api_key: str | None = None):
        self.client = OpenAI(api_key=api_key)

    def extract(self, text: str, screenshot: bytes | None) -> List[Content]:
        messages = self._build_messages(text, screenshot)
        response = self.client.chat.completions.create(
            model="gpt-4o",
            messages=messages,
            response_format={ "type": "json_object" },
            temperature=0.0
        )
        return self._parse_response(response.choices[0].message.content)

    def _build_messages(self, text: str, screenshot: bytes | None):
        messages = [
            {
                "role": "system",
                "content": "You are a document analyst. Extract structured content from the page. "
                           "Return JSON with 'contents' array. Use exact ContentType values."
            }
        ]

        user_content = []
        if text.strip():
            user_content.append({"type": "text", "text": text})

        if screenshot:
            b64 = base64.b64encode(screenshot).decode()
            user_content.append({
                "type": "image_url",
                "image_url": {"url": f"data:image/png;base64,{b64}"}
            })

        messages.append({"role": "user", "content": user_content})
        return messages

    def _parse_response(self, raw: str) -> List[Content]:
        try:
            data = json.loads(raw)
            contents = []
            for item in data.get("contents", []):
                ctype = item["type"]
                if ctype == "header":
                    contents.append(HeaderContent(text=item["text"]))
                elif ctype == "footer":
                    contents.append(FooterContent(text=item["text"]))
                elif ctype == "paragraph":
                    contents.append(ParagraphContent(text=item["text"]))
                elif ctype == "table":
                    contents.append(TableContent(**item))
                elif ctype == "image":
                    contents.append(ImageContent(**item))
                elif ctype == "chart":
                    contents.append(ChartContent(**item))
            return contents
        except Exception as e:
            print(f"GPT-4o parse error: {e}")
            return [ParagraphContent(text=item["text"])]  # fallback