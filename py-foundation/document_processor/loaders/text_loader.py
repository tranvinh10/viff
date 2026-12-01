from pathlib import Path

from document_processor.loaders.base import BaseLoader

class TextLoader(BaseLoader):
    def load(self, filepath: Path) -> str:
        return filepath.read_text(encoding="utf-8")