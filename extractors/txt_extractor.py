from .base_extractor import BaseExtractor
from sanitizer.text_sanitizer import TextSanitizer


class TXTExtractor(BaseExtractor):
    """Extract text from  text files."""

    def extract(self, file_path: str, sanitize: bool = False) -> str:
         with open(file_path, "r", encoding="utf-8") as file:
             text = file.read()

         if sanitize:
            text = TextSanitizer.sanitize(text)

         return text