document_processor/
├── models/document.py      → Document (dataclass): "hình dạng dữ liệu" sau khi xử lý xong 1 file
├── loaders/                → đọc RAW file → trả về text
│   ├── base.py             →   interface chung (BaseLoader)
│   ├── text_loader.py      →   đọc .txt
│   └── pdf_loader.py       →   đọc .pdf (dùng pypdf)
└── processors/validator.py → kiểm tra file HỢP LỆ trước khi đưa vào loader