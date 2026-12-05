from document_processor.models.chunk import Chunk


def split_text(text: str, chunk_size: int = 500, chunk_overlap: int = 100):
    """Chia text theo ký tự, có overlap. Yield từng tuple (chunk_text, start_char, end_char)."""
    if chunk_size <= 0:
        raise ValueError("chunk_size phải lớn hơn 0")
    if chunk_overlap < 0:
        raise ValueError("chunk_overlap không được âm")
    if chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap phải nhỏ hơn chunk_size")
    if not text:
        return  # generator: return trơn = dừng ngay, không yield gì

    start = 0
    text_length = len(text)

    while start < text_length:
        end = min(start + chunk_size, text_length)
        yield (text[start:end], start, end)
        if end == text_length:
            break
        start = end - chunk_overlap


def chunk_document(document, chunk_size: int = 500, chunk_overlap: int = 100):
    """Nhận Document đã load, trả về List[Chunk]."""
    raw_chunks = split_text(document.content, chunk_size=chunk_size, chunk_overlap=chunk_overlap)

    chunks = []
    for index, (text, start, end) in enumerate(raw_chunks):
        chunk_id = f"{document.id}_chunk_{index:03d}"
        # dict mới mỗi lần - không mutate document.metadata gốc
        metadata = {
            **document.metadata,          # giữ lại metadata gốc (vd: access_level, department)
            "filename": document.filename, # vì thông tin phân quyền thường đi theo cấp document
            "file_type": document.file_type, # chunk cần kế thừa để filter theo quyền truy cập lúc retrieval
            "source": document.file_path,
        }
        chunks.append(Chunk(
            chunk_id=chunk_id,
            document_id=document.id,
            chunk_index=index,
            text=text,
            start_char=start,
            end_char=end,
            metadata=metadata,
        ))

    return chunks