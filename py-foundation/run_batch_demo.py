import logging
from pathlib import Path

from document_processor.processors.validator import discover_files
from document_processor.processors.batch import process_batch, export_chunks_to_json, export_report_to_json

# Cấu hình logging Ở ĐÂY (tầng ứng dụng), không phải trong batch.py
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("batch_processing.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)

INPUT_DIR = Path(__file__).parent / "data"
OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

# không còn tận dụng được lợi ích tiết kiệm bộ nhớ của generator ở bước đó.
# Generator chỉ giúp tiết kiệm bộ nhớ ở phần danh sách đường dẫn đầu vào
# chứ chưa biến toàn bộ batch pipeline thành streaming
filepaths = list(discover_files(INPUT_DIR))
chunks, report = process_batch(filepaths)

export_chunks_to_json(chunks, OUTPUT_DIR / "chunks.json")
export_report_to_json(report, OUTPUT_DIR / "batch_report.json")

print(f"Tổng số file: {report.total_files}")
print(f"Thành công: {report.successful_files} | Thất bại: {report.failed_files}")
print(f"Tổng số chunk: {report.total_chunks}")