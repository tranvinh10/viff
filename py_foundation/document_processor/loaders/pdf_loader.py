from pathlib import Path

from pypdf import PdfReader

from document_processor.loaders.base import BaseLoader


class PDFLoader(BaseLoader):
    def load(self, filepath: Path) -> str:
        reader = PdfReader(filepath)

        pages_text = []
        for page in reader.pages:
            text = page.extract_text()
            if text:
                pages_text.append(text)

        if not pages_text:
            raise ValueError(f"Không trích xuất được nội dung từ PDF: {filepath}")

        return "\n".join(pages_text)