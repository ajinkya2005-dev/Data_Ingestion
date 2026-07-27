from .base_extractor import BaseExtractor
from sanitizer.text_sanitizer import TextSanitizer


class TXTExtractor(BaseExtractor):
    """Extract text from  text files."""

    def extract(self, file_path: str) -> str:
         with open(file_path, "r", encoding="utf-8") as file:
             text = file.read()

         return TextSanitizer.sanitize(text)