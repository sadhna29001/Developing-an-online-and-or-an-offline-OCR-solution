from PIL import Image
import pytesseract
import cv2
import numpy as np


def extract_text_from_image(path: str) -> str:
    """Load an image and perform OCR on it using Tesseract."""
    # read with cv2 for potential preprocessing
    img = cv2.imread(path)
    if img is None:
        raise FileNotFoundError(f"Image not found: {path}")

    # convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # optional thresholding
    _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    pil_img = Image.fromarray(thresh)
    text = pytesseract.image_to_string(pil_img)
    return text
