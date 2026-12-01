import pytest
from pathlib import Path

from document_processor.processors.pipeline import process_file

# fixture = hàm chuẩn bị dữ liệu/môi trường sẵn, để test dùng lại mà không phải viết lặp lại.
@pytest.fixture
# tmp_path ở đây là 1 fixture có sẵn của pytest
# ỗi lần 1 test chạy, pytest tự tạo 1 thư mục tạm riêng biệt, test xong tự xóa
def sample_txt_file(tmp_path: Path) -> Path:
    filepath = tmp_path / "sample.txt"
    filepath.write_text("Python is great. " * 50, encoding="utf-8")
    return filepath


@pytest.fixture
def sample_pdf_file(tmp_path: Path) -> Path:
    from fpdf import FPDF

    filepath = tmp_path / "sample.pdf"
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    pdf.multi_cell(0, 10, "Artificial Intelligence is transforming enterprise software.")
    pdf.output(str(filepath))
    return filepath

# test function của pytest
# Pytest tự nhận diện: bất kỳ hàm nào tên bắt đầu bằng test_, 
# nằm trong file test_*.py, đều được coi là 1 test case.
def test_process_file_txt_returns_chunks(sample_txt_file):
    chunks = process_file(sample_txt_file, chunk_size=200, chunk_overlap=50)
    # assert <điều kiện>. Nếu điều kiện là False, pytest raise AssertionError ngay tại dòng đó
    assert len(chunks) > 1
    assert chunks[0].document_id == "sample"
    assert chunks[0].chunk_id == "sample_chunk_000"
    assert chunks[1].chunk_index == 1
    assert chunks[0].metadata["file_type"] == "txt"


def test_process_file_pdf_returns_chunks(sample_pdf_file):
    chunks = process_file(sample_pdf_file)
    assert len(chunks) >= 1
    assert "Artificial Intelligence" in chunks[0].text
    assert chunks[0].metadata["file_type"] == "pdf"


def test_process_file_chunk_positions_match_original_text(sample_txt_file):
    original_text = sample_txt_file.read_text(encoding="utf-8")
    chunks = process_file(sample_txt_file, chunk_size=200, chunk_overlap=50)
    for chunk in chunks:
        assert original_text[chunk.start_char:chunk.end_char] == chunk.text


def test_process_file_raises_for_unsupported_extension(tmp_path):
    filepath = tmp_path / "image.png"
    filepath.write_bytes(b"fake")
    with pytest.raises(ValueError):
        process_file(filepath)


def test_process_file_raises_for_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        process_file(tmp_path / "ghost.txt")