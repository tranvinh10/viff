from pathlib import Path
from document_processor.processors.pipeline import process_file

DATA_DIR = Path(__file__).parent / "data"

for filename in ["sample.txt", "sample.pdf"]:
    filepath = DATA_DIR / filename
    print(f"\n{'='*60}\nFILE: {filepath}")

    chunks = process_file(filepath)
    print(f"Số lượng chunk: {len(chunks)}")

    for chunk in chunks:
        print("-" * 40)
        print("chunk_id   :", chunk.chunk_id)
        print("document_id:", chunk.document_id)
        print("chunk_index:", chunk.chunk_index)
        print("start/end  :", chunk.start_char, chunk.end_char)
        print("metadata   :", chunk.metadata)
        print("text preview:", chunk.text[:80])