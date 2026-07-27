from .base_extractor import BaseExtractor
from sanitizer.text_sanitizer import TextSanitizer


class MarkdownExtractor(BaseExtractor):
    """Extract text from Markdown files."""

    def extract(self, file_path: str) -> str:
         with open(file_path, "r", encoding="utf-8") as file:
             text = file.read()

         return TextSanitizer.sanitize(text)