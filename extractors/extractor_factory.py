from pathlib import Path

from .pdf_extractor import PDFExtractor
from .docx_extractor import DOCXExtractor
from .txt_extractor import TXTExtractor
from .markdown_extractor import MarkdownExtractor


class ExtractorFactory:

    @staticmethod
    def get_extractor(file_path: str):

        extension = Path(file_path).suffix.lower()

        extractors = {
            ".pdf": PDFExtractor,
            ".docx": DOCXExtractor,
            ".txt": TXTExtractor,
            ".md": MarkdownExtractor,
        }

        extractor = extractors.get(extension)

        if extractor is None:
            raise ValueError(f"Unsupported file type: {extension}")

        return extractor()