from pathlib import Path
from fpdf import FPDF

# Chạy một lần để tạo ra Data test

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

(DATA_DIR / "sample.txt").write_text(
    "Python is a high-level, general-purpose programming language. "
    "It is widely used in machine learning, data science, and automation. " * 5,
    encoding="utf-8",
)

pdf = FPDF()
pdf.add_page()
pdf.set_font("Helvetica", size=12)
pdf.multi_cell(0, 10, "Artificial Intelligence is transforming enterprise software.")
pdf.output(str(DATA_DIR / "sample.pdf"))

print("Đã tạo data/sample.txt và data/sample.pdf")