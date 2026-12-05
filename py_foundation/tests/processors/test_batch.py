import json
import pytest
from pathlib import Path

from document_processor.processors.batch import (
    process_batch,
    export_chunks_to_json,
    export_report_to_json,
)


def test_process_batch_isolates_errors_and_continues(tmp_path):
    """1 file lỗi (đứng TRƯỚC) không được làm dừng việc xử lý file hợp lệ phía sau."""
    bad_file = tmp_path / "image.png"
    bad_file.write_bytes(b"fake")

    good_file = tmp_path / "doc.txt"
    good_file.write_text("Nội dung hợp lệ. " * 30, encoding="utf-8")

    chunks, report = process_batch([bad_file, good_file])

    assert report.total_files == 2
    assert report.successful_files == 1
    assert report.failed_files == 1
    assert report.total_chunks == len(chunks)
    assert len(chunks) > 0  # file tốt vẫn được xử lý dù file trước nó lỗi


def test_process_batch_report_records_error_message(tmp_path):
    bad_file = tmp_path / "image.png"
    bad_file.write_bytes(b"fake")

    _, report = process_batch([bad_file])

    failed = report.file_results[0]
    assert failed.status == "failed"
    assert failed.error is not None
    assert failed.chunk_count == 0


def test_export_chunks_to_json_creates_valid_json(tmp_path):
    good_file = tmp_path / "doc.txt"
    good_file.write_text("Nội dung hợp lệ. " * 30, encoding="utf-8")

    chunks, _ = process_batch([good_file])
    output_path = tmp_path / "chunks.json"
    export_chunks_to_json(chunks, output_path)

    data = json.loads(output_path.read_text(encoding="utf-8"))
    assert len(data) == len(chunks)
    assert data[0]["chunk_id"] == chunks[0].chunk_id
    assert data[0]["text"] == chunks[0].text


def test_export_report_to_json_creates_valid_json(tmp_path):
    good_file = tmp_path / "doc.txt"
    good_file.write_text("Nội dung hợp lệ. " * 30, encoding="utf-8")

    _, report = process_batch([good_file])
    output_path = tmp_path / "report.json"
    export_report_to_json(report, output_path)

    data = json.loads(output_path.read_text(encoding="utf-8"))
    assert data["total_files"] == 1
    assert data["successful_files"] == 1