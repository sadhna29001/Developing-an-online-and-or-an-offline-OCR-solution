# OCR Solution

This project provides an online/offline OCR (Optical Character Recognition) solution built in Python. It includes:

- `ocr_app` package with core OCR functionality.
- A simple HTTP API (FastAPI) for online usage.
- A CLI entrypoint for offline text extraction from images.

## Getting Started

**Prerequisites:** make sure you have a Python 3 installation with `python3-venv` available. On Ubuntu/Debian:

```bash
sudo apt update && sudo apt install python3-venv tesseract-ocr libtesseract-dev pkg-config
```

Then create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```
Run the server:

```bash
uvicorn ocr_app.server:app --reload
```

Extract text from an image locally:

```bash
python -m ocr_app.ocr_cli path/to/image.png
```

## Tests

```bash
python -m pytest
```
