from dataclasses import dataclass, field
from typing import Any

@dataclass
class Document:
    # Khai báo 7 attributes.
    # Trừ metadata, bắt buộc phải có giá trị cụ thể cho từng document
    id: str
    filename: str
    file_path: str
    file_type: str
    file_size: int
    content: str
    # default_factory=dict tạo một dict mới cho mỗi instance thay vì share chung 1 object.
    metadata: dict[str, Any] = field(default_factory=dict)
    # Document là một Python object
    # to_dict chuyển sang dict để có thể đổi sang JSON (json.dump())
    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "filename": self.filename,
            "file_path": self.file_path,
            "file_type": self.file_type,
            "file_size": self.file_size,
            "content": self.content,
            "metadata": self.metadata,
        }

if __name__ == "__main__":
    doc1 = Document(
        id="doc_001",
        filename="python.pdf",
        file_path="data/python.pdf",
        file_type="pdf",
        file_size=102400,
        content="Python is a programming language."
    )

    doc2 = Document(
        id="doc_002",
        filename="ai.txt",
        file_path="data/ai.txt",
        file_type="txt",
        file_size=2048,
        content="Artificial Intelligence."
    )

    doc1.metadata["source"] = "upload"

    print(doc1.to_dict())
    print(doc2.to_dict())