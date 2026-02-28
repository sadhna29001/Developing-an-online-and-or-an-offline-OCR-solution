from fastapi import FastAPI, File, UploadFile
from .ocr import extract_text_from_image
import shutil
import tempfile

app = FastAPI()

@app.post("/ocr")
async def ocr_endpoint(file: UploadFile = File(...)):
    """Receive an image upload, save temporarily, and return extracted text."""
    suffix = file.filename.split(".")[-1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=f".{suffix}") as tmp:
        shutil.copyfileobj(file.file, tmp)
        tmp_path = tmp.name
    text = extract_text_from_image(tmp_path)
    return {"text": text}
