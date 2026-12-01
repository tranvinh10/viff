from dataclasses import dataclass, field

# Thiết kế Chunk và Metadata
@dataclass
class Chunk:
    chunk_id: str
    document_id: str
    chunk_index: int
    text: str
    start_char: int
    end_char: int
    metadata: dict = field(default_factory=dict)