import sys
from extractors.extractor_factory import ExtractorFactory

# Default file path
file_path = "samples/sample.pdf"

# If a file path is passed as a command line argument, use it
if len(sys.argv) > 1:
    file_path = sys.argv[1]

try:
    extractor = ExtractorFactory.get_extractor(file_path)
    text = extractor.extract(file_path)
    print(text)
except Exception as e:
    print(f"Error extracting {file_path}: {e}", file=sys.stderr)
    sys.exit(1)