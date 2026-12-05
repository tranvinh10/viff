from pathlib import Path
import uuid

from document_processor.models.document import Document
from document_processor.processors.validator import validate_file
from document_processor.processors.loader_factory import get_loader
from document_processor.processors.chunker import chunk_document

# pipeline xử lý một file
def process_file(filepath, chunk_size: int = 500, chunk_overlap: int = 100):
    """
    Validator -> Loader -> Document -> Chunker -> List[Chunk]
    Không catch lỗi ở đây: để lỗi nổi lên cho caller quyết định
    (log + skip hay dừng hẳn — việc này thuộc về M5 batch runner).
    """
    filepath = Path(filepath)

    validate_file(filepath)

    file_type = filepath.suffix.lower().lstrip(".")
    loader = get_loader(file_type)
    content = loader.load(filepath)

    document = Document(
        # không phụ thuộc tên file -> 2 file khác nhau (dù trùng tên) không bao giờ trùng id
        id=str(uuid.uuid4()),  
        filename=filepath.name,
        file_path=str(filepath),
        file_type=file_type,
        file_size=filepath.stat().st_size,
        content=content,
        metadata={"source": "pipeline", "status": "loaded"},
    )

    return chunk_document(document, chunk_size=chunk_size, chunk_overlap=chunk_overlap)

