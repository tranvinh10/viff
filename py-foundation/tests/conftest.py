import pytest
from pathlib import Path


@pytest.fixture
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