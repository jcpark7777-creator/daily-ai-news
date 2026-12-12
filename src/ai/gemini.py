import os

from google import genai
from google.genai import types

from .base import AIProvider

DEFAULT_MODEL = "gemini-3.8-flash"


class GeminiProvider(AIProvider):
    def __init__(self, model: str | None = None):
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError("GEMINI_API_KEY 환경 변수가 설정되지 않았습니다.")
        self.client = genai.Client(api_key=api_key)
        self.model = model or os.environ.get("GEMINI_MODEL") or DEFAULT_MODEL

    def generate_json(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.2,
                # 응답이 잘려 JSON이 깨지는 일을 줄이기 위해 상한을 명시합니다.
                max_output_tokens=16384,
            ),
        )
        return response.text or "{}"
