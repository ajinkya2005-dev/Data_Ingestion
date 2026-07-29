import sys
from extractors.extractor_factory import ExtractorFactory

file_path = "samples/sample_text.txt"

try:
    extractor = ExtractorFactory.get_extractor(file_path)
    text = extractor.extract(file_path, sanitize = False)
    print(text)
except Exception as e:
    print(f"Error extracting {file_path}: {e}", file=sys.stderr)
    sys.exit(1)