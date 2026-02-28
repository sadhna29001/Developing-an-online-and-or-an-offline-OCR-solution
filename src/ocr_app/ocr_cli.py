import argparse
from .ocr import extract_text_from_image

def main():
    parser = argparse.ArgumentParser(description="Extract text from an image file")
    parser.add_argument("image", help="Path to the image file")
    args = parser.parse_args()

    text = extract_text_from_image(args.image)
    print(text)


if __name__ == "__main__":
    main()
