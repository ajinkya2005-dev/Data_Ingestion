from docling.document_converter import DocumentConverter
from .base_extractor import BaseExtractor


class DOCXExtractor(BaseExtractor):
    """Extract text from DOCX documents using Docling."""

    def __init__(self):
        self.converter = DocumentConverter()

    def extract(self, file_path: str) -> str:
        result = self.converter.convert(file_path)
        return result.document.export_to_markdown()