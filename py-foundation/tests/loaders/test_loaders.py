import pytest
from pathlib import Path

from document_processor.loaders.text_loader import TextLoader
from document_processor.loaders.pdf_loader import PDFLoader

# fixture = hàm chuẩn bị dữ liệu/môi trường sẵn, để test dùng lại mà không phải viết lặp lại.
@pytest.fixture
def sample_txt(tmp_path: Path) -> Path:
    """File .txt tạm, có nội dung thật, tự xóa sau khi test xong."""
    filepath = tmp_path / "python.txt"
    filepath.write_text(
        "Python is a high-level programming language.\n"
        "It is widely used in AI, web development, and automation.",
        encoding="utf-8",
    )
    return filepath


@pytest.fixture
def sample_pdf(tmp_path: Path) -> Path:
    """File PDF tạm, có text thật (không phải PDF rỗng)."""
    from fpdf import FPDF

    filepath = tmp_path / "ai.pdf"
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    pdf.multi_cell(0, 10, "Artificial Intelligence is transforming enterprise software.")
    pdf.output(str(filepath))
    return filepath


def test_text_loader_reads_content(sample_txt):
    content = TextLoader().load(sample_txt)
    assert isinstance(content, str)
    assert "Python" in content


def test_pdf_loader_reads_content(sample_pdf):
    content = PDFLoader().load(sample_pdf)
    assert isinstance(content, str)
    assert "Artificial Intelligence" in content


def test_text_loader_raises_if_file_missing(tmp_path):
    missing_file = tmp_path / "does_not_exist.txt"
    with pytest.raises(FileNotFoundError):
        TextLoader().load(missing_file)


def test_pdf_loader_raises_on_empty_pdf(tmp_path):
    """PDF không trang nào có text (vd: scan ảnh) phải raise, không âm thầm trả rỗng."""
    from fpdf import FPDF

    filepath = tmp_path / "empty.pdf"
    pdf = FPDF()
    pdf.add_page()  # trang trắng, không set font/text
    pdf.output(str(filepath))

    with pytest.raises(ValueError):
        PDFLoader().load(filepath)