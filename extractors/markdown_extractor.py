from .base_extractor import BaseExtractor
from sanitizer.text_sanitizer import TextSanitizer


class MarkdownExtractor(BaseExtractor):
    """Extract text from Markdown files."""

    def extract(self, file_path: str,sanitize: bool=False) -> str:
         with open(file_path, "r", encoding="utf-8") as file:
             text = file.read()

         if sanitize:
             text = TextSanitizer.sanitize(text)     


         return text