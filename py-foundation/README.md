# Document Processor

A Python-based document processing pipeline for loading, validating, chunking, and processing PDF and TXT documents.

This project is part of my AI Engineering learning roadmap. It focuses on building a modular document processing system that can serve as the foundation for a future RAG (Retrieval-Augmented Generation) pipeline.

## Features

- **Document Validation**: Validate file existence, file type, and file size.
- **Multiple Loaders**: Extract text from PDF and TXT files.
- **Loader Factory**: Select the appropriate loader based on file extension.
- **Document Chunking**: Split document content into smaller chunks with configurable overlap.
- **Metadata Management**: Track document IDs, chunk IDs, chunk positions, and metadata.
- **Batch Processing**: Process multiple documents in one execution.
- **Error Isolation**: Handle individual document failures without stopping the entire batch.
- **JSON Export**: Export processed chunks and batch reports to JSON.
- **Logging**: Track document processing activities and errors.

## Project Structure

```text
py-foundation/
│
├── data/
│   ├── sample.txt
│   └── sample.pdf
│
├── document_processor/
│   ├── loaders/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── text_loader.py
│   │   └── pdf_loader.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── document.py
│   │   └── chunk.py
│   │
│   └── processors/
│       ├── __init__.py
│       ├── batch.py
│       ├── chunker.py
│       ├── loader_factory.py
│       ├── pipeline.py
│       └── validator.py
│
├── scripts/
│   └── make_sample_data.py
│
├── output/
│   ├── chunks.json
│   └── batch_report.json
│
├── tests/
│   ├── loaders/
│   │   └── test_loaders.py
│   └── processors/
│       ├── test_batch.py
│       └── test_pipeline.py
│
├── run_batch_demo.py
├── run_pipeline_demo.py
├── pytest.ini
└── README.md
```

## Architecture Overview

The project is organized into three main layers:

### 1. Loaders

Responsible for extracting raw text from different document formats.

| Module           | Responsibility                     |
| ---------------- | ---------------------------------- |
| `base.py`        | Define the common loader interface |
| `text_loader.py` | Read TXT documents                 |
| `pdf_loader.py`  | Extract text from PDF documents    |

### 2. Models

Define the data structures used throughout the processing pipeline.

**Document**

Represents an input document after loading.

Main attributes:

- `id`: Unique document identifier.
- `filename`: Original file name.
- `file_path`: Document location.
- `file_type`: Document format.
- `file_size`: File size in bytes.
- `content`: Extracted text.
- `metadata`: Additional document information.

**Chunk**

Represents a smaller piece of document content.

Main attributes:

- `chunk_id`: Unique chunk identifier.
- `document_id`: ID of the source document.
- `chunk_index`: Position of the chunk within the document.
- `text`: Chunk content.
- `start_char`: Starting character position.
- `end_char`: Ending character position.
- `metadata`: Additional metadata inherited from the document.

### 3. Processors

Responsible for document validation, loading coordination, chunking, and batch processing.

| Module              | Responsibility                                  |
| ------------------- | ----------------------------------------------- |
| `validator.py`      | Discover files and validate input documents     |
| `loader_factory.py` | Select the appropriate loader                   |
| `chunker.py`        | Split document text into chunks                 |
| `pipeline.py`       | Process a single document                       |
| `batch.py`          | Process multiple documents and generate reports |

### Processing Flow

**Single Document Pipeline**

```text
Input File
    |
    v
File Validation
    |
    v
Loader Factory
    |
    v
Document Loader
    |
    v
Document Object
    |
    v
Text Chunking
    |
    v
Metadata Generation
    |
    v
List of Chunks
```

**Batch Processing Pipeline**

```text
Input Directory
    |
    v
File Discovery
    |
    v
Process Each File
    |
    +---- Success ---> Collect Chunks
    |
    +---- Failure ---> Record Error
    |
    v
Generate Batch Report
    |
    v
Export JSON Results
```

## Installation

### Requirements

- Python 3.10 or later.
- pip.

### 1. Clone the repository

```bash
git clone https://github.com/tranvinh10/viff.git
cd viff/py-foundation
```

### 2. Create a virtual environment

**Windows (PowerShell)**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install pypdf pytest
```

For generating sample PDF and TXT files:

```bash
pip install fpdf2
```

For test coverage:

```bash
pip install pytest-cov
```

## Usage

Run all commands from the `py-foundation/` directory.

### 1. Generate Sample Data

Generate sample PDF and TXT documents:

```bash
python scripts/make_sample_data.py
```

This creates:

```text
data/
├── sample.txt
└── sample.pdf
```

### 2. Process a Single Document

Run the single-document pipeline demo:

```bash
python run_pipeline_demo.py
```

The demo processes the sample TXT and PDF files and displays:

- Number of generated chunks.
- Chunk ID.
- Document ID.
- Chunk index.
- Character positions.
- Metadata.
- Text preview.

You can also use the pipeline directly:

```python
from pathlib import Path

from document_processor.processors.pipeline import process_file

filepath = Path("data/sample.txt")

chunks = process_file(filepath)

for chunk in chunks:
    print(chunk.text)
    print(chunk.metadata)
```

The `process_file()` function supports configurable chunk parameters:

```python
chunks = process_file(
    filepath,
    chunk_size=500,
    chunk_overlap=100
)
```

### 3. Process Multiple Documents

Run the batch processing demo:

```bash
python run_batch_demo.py
```

The demo:

1. Discovers files inside the `data/` directory.
2. Processes each file independently.
3. Collects successfully generated chunks.
4. Records failed documents and error messages.
5. Exports chunks and processing reports.

Generated output:

```text
output/
├── chunks.json
└── batch_report.json
```

The batch processor can also be used directly:

```python
from pathlib import Path

from document_processor.processors.batch import (
    process_batch,
    export_chunks_to_json,
    export_report_to_json,
)

filepaths = [
    Path("data/sample.txt"),
    Path("data/sample.pdf"),
]

chunks, report = process_batch(filepaths)

export_chunks_to_json(chunks, Path("output/chunks.json"))
export_report_to_json(report, Path("output/batch_report.json"))

print(report)
```

## Chunking Configuration

The default chunking configuration is:

| Parameter       | Default | Description                                                 |
| --------------- | ------: | ----------------------------------------------------------- |
| `chunk_size`    |     500 | Maximum number of characters per chunk                      |
| `chunk_overlap` |     100 | Number of overlapping characters between consecutive chunks |

The chunker uses character-based splitting rather than token-based splitting.

The actual chunk boundaries depend on the configured chunk size and overlap.

## Output Format

### Chunk JSON

Each generated chunk contains information similar to:

```json
{
  "chunk_id": "document-id_chunk_000",
  "document_id": "document-id",
  "chunk_index": 0,
  "text": "Example document content...",
  "start_char": 0,
  "end_char": 500,
  "metadata": {
    "filename": "sample.txt",
    "file_type": "txt",
    "source": "data/sample.txt"
  }
}
```

### Batch Report

The batch report includes:

- `total_files`: Total number of input files.
- `successful_files`: Number of successfully processed files.
- `failed_files`: Number of failed files.
- `total_chunks`: Total number of generated chunks.
- `file_results`: Individual processing results for each file.

Each file result contains its path, processing status, chunk count, and error message when applicable.

## Error Handling

The project handles errors at different processing levels:

- **Validation**: Reject unsupported formats, missing files, and files exceeding the configured size limit.
- **Loaders**: Raise exceptions when documents cannot be read or PDF text cannot be extracted.
- **Pipeline**: Allow processing errors to propagate to the caller.
- **Batch Processing**: Isolate individual file failures and continue processing remaining files.

This design prevents a single failed document from stopping the entire batch.

## Logging

The batch demo configures logging at the application entry point.

It outputs logs to both:

- Console.
- `batch_processing.log`.

Logging helps track document processing activities and investigate failures.

## Testing

The project uses `pytest`.

Run all tests:

```bash
pytest -v
```

Collect tests without executing them:

```bash
pytest --collect-only -q
```

Run tests with coverage:

```bash
pytest --cov=document_processor --cov-report=term-missing
```

Tests cover:

- TXT and PDF loaders.
- File loading errors.
- Document processing and chunk generation.
- Chunk positions and document IDs.
- Batch error isolation.
- JSON export.

## Limitations

Current limitations:

- Supports PDF and TXT documents only.
- PDF processing extracts text but does not perform OCR on scanned documents.
- Chunking is character-based, not token-based or semantic.
- No embedding generation.
- No vector database integration.
- No retrieval or RAG query pipeline.
- File validation currently enforces a 10 MB maximum file size.

## Learning Objectives

This project is designed to practice core Python engineering concepts relevant to AI application development:

- Object-oriented programming and dataclasses.
- Abstract base classes and factory patterns.
- Iterators and generators.
- File handling and resource management.
- Exception handling and logging.
- Type hints and modular architecture.
- Unit testing and test coverage.
- Batch processing and JSON serialization.

---

**Project:** Python Foundation – AI Engineering Roadmap

**Repository:** https://github.com/tranvinh10/viff
