import json
import logging
from dataclasses import dataclass, field, asdict
from pathlib import Path

from document_processor.processors.pipeline import process_file
from document_processor.models.chunk import Chunk

logger = logging.getLogger(__name__)


@dataclass
class FileResult:
    """Kết quả xử lý của 1 file trong batch."""
    filepath: str
    status: str                 # "success" | "failed"
    chunk_count: int = 0
    error: str | None = None


@dataclass
class BatchReport:
    """M5.5: tổng kết toàn bộ batch."""
    total_files: int
    successful_files: int
    failed_files: int
    total_chunks: int
    file_results: list[FileResult] = field(default_factory=list)

    def to_dict(self) -> dict:
        return asdict(self)


def process_batch(filepaths: list[Path]) -> tuple[list[Chunk], BatchReport]:
    """
    Mission: xử lý nhiều file; 1 file lỗi KHÔNG làm dừng cả batch.
    """
    all_chunks: list[Chunk] = []
    file_results: list[FileResult] = []

    for filepath in filepaths:
        filepath = Path(filepath)
        logger.info("Bắt đầu xử lý: %s", filepath)

        try:
            chunks = process_file(filepath)
        except Exception as error:
            # M5.2: cô lập lỗi TẠI ĐÂY — log lại rồi continue, không để crash cả batch
            logger.exception("Lỗi khi xử lý %s: %s", filepath, error)
            file_results.append(FileResult(filepath=str(filepath), status="failed", error=str(error)))
            continue

        logger.info("Thành công: %s -> %d chunk", filepath, len(chunks))
        all_chunks.extend(chunks)
        file_results.append(FileResult(filepath=str(filepath), status="success", chunk_count=len(chunks)))

    report = BatchReport(
        total_files=len(filepaths),
        successful_files=sum(1 for r in file_results if r.status == "success"),
        failed_files=sum(1 for r in file_results if r.status == "failed"),
        total_chunks=len(all_chunks),
        file_results=file_results,
    )
    return all_chunks, report


def export_chunks_to_json(chunks: list[Chunk], output_path: Path) -> None:
    """M5.4: xuất danh sách Chunk ra JSON."""
    output_path = Path(output_path)
    data = [asdict(chunk) for chunk in chunks]
    output_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    logger.info("Đã xuất %d chunk ra %s", len(chunks), output_path)


def export_report_to_json(report: BatchReport, output_path: Path) -> None:
    """M5.5: xuất batch report ra JSON."""
    output_path = Path(output_path)
    output_path.write_text(json.dumps(report.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8")
    logger.info("Đã xuất báo cáo batch ra %s", output_path)