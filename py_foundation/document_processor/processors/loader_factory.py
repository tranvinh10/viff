from document_processor.loaders.base import BaseLoader
from document_processor.loaders.text_loader import TextLoader
from document_processor.loaders.pdf_loader import PDFLoader

_LOADER_REGISTRY: dict[str, type] = {
    "txt": TextLoader,
    "pdf": PDFLoader,
}
# chọn Loader phù hợp với định dạng file
def get_loader(file_type: str) -> BaseLoader:
    loader_cls = _LOADER_REGISTRY.get(file_type.lower())
    if loader_cls is None:
        raise ValueError(f"Không hỗ trợ file_type: {file_type}")
    return loader_cls()