from docling.document_converter import DocumentConverter
from .base_extractor import BaseExtractor
from sanitizer.text_sanitizer import TextSanitizer


class DOCXExtractor(BaseExtractor):
    """Extract text from DOCX documents using Docling."""

    def __init__(self):
        self.converter = DocumentConverter()

    def extract(self, file_path: str,sanitize: bool = False) -> str:
        result = self.converter.convert(file_path)
        text = result.document.export_to_markdown()

        if sanitize:
            text = TextSanitizer.sanitize(text)

        return text