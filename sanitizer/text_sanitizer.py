import re


class TextSanitizer:
    @staticmethod
    def remove_extra_spaces(text: str) -> str:
        """Replace multiple spaces with a single space."""
        return re.sub(r"[ ]{2,}", " ", text)

    @staticmethod
    def remove_extra_blank_lines(text: str) -> str:
        """Replace multiple blank lines with a maximum of one blank line."""
        return re.sub(r"\n{3,}", "\n\n", text)

    @staticmethod
    def remove_tabs(text: str) -> str:
        """Replace tabs with a single space."""
        return text.replace("\t", " ")

    @staticmethod
    def remove_carriage_returns(text: str) -> str:
        """Remove carriage return characters."""
        return text.replace("\r", "")

    @staticmethod
    def strip_text(text: str) -> str:
        """Remove leading and trailing whitespace."""
        return text.strip()

    @classmethod
    def sanitize(cls, text: str) -> str:
        """Apply all sanitisation steps."""

        text = cls.remove_tabs(text)
        text = cls.remove_carriage_returns(text)
        text = cls.remove_extra_spaces(text)
        text = cls.remove_extra_blank_lines(text)
        text = cls.strip_text(text)

        return text