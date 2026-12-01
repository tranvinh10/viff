from pathlib import Path
from typing import Iterator

def discover_files(directory: Path) -> Iterator[Path]:
    if not directory.exists():
        raise FileNotFoundError(f"Thư mục không tồn tại: {directory}")
    if not directory.is_dir():
        raise NotADirectoryError(f"Đường dẫn không phải thư mục: {directory}")

    # rglob("*") đệ quy (r = recursive) vào tất cả thư mục con
    for path in directory.rglob("*"):
        if path.is_file():
            # trả từng file một, theo nhu cầu (lazy), không load toàn bộ path vào RAM cùng lúc (eagler)
            yield path  


MAX_FILE_SIZE = 10 * 1024 * 1024 # 10 MB
SUPPORTED_EXTENSIONS = {".pdf", ".txt"}

# Chưa validate được file zip 
def validate_file(filepath: Path) -> None:
    if not filepath.exists():
        raise FileNotFoundError(f"File không tồn tại: {filepath}")

    if not filepath.is_file():
        raise ValueError(f"Đường dẫn không phải file: {filepath}")

    # chuẩn hóa về cùng 1 dạng chữ trước khi so sánh.
    if filepath.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Định dạng không hỗ trợ: {filepath.suffix}")

    file_size = filepath.stat().st_size
    if file_size > MAX_FILE_SIZE:
        raise ValueError(f"File vượt quá kích thước cho phép: {file_size} bytes")


if __name__ == "__main__":
    def create_sample_documents():
        base = Path("examples/sample_documents")
        (base / "nested").mkdir(parents=True, exist_ok=True)

        for f in [
            base / "python.txt",
            base / "ai.pdf",
            base / "image.png",
            base / "notes.TXT",
            base / "nested" / "machine_learning.txt",
        ]:
            f.touch()

    create_sample_documents()

    data_dir = Path("examples/sample_documents")
    for filepath in discover_files(data_dir):
        try:
            validate_file(filepath)
            print(f"VALID: {filepath.name}")
        # Lỗi vẫn quăng ra except rồi tiếp tục loop
        except (FileNotFoundError, ValueError) as error:
            print(f"INVALID: {filepath.name} - {error}")

