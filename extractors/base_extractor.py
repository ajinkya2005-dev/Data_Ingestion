from abc import ABC, abstractmethod


class BaseExtractor(ABC):
    """Abstract base class for all document extractors."""

    @abstractmethod
    def extract(self, file_path: str) -> str:
        """Extract text from a document."""
        pass
