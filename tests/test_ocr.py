import os
from ocr_app.ocr import extract_text_from_image

def test_extract_text(tmp_path):
    # create a simple image with text using PIL
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (200, 100), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    d.text((10, 40), "Hello", fill=(0, 0, 0))
    file_path = tmp_path / "test.png"
    img.save(file_path)

    text = extract_text_from_image(str(file_path))
    assert "Hello" in text
