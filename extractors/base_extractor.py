from abc import ABC, abstractmethod


class BaseExtractor(ABC):
    @abstractmethod
    def extract(self, file_path: str, sanitize: bool = False) -> str:
        """Extract text from a document."""
        pass
