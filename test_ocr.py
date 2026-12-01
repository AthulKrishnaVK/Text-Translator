
from ocr_processor import extract_text

print("\n===== IMAGE TEXT EXTRACTION =====")

image_path = input("Enter image path: ").strip()

try:
    text = extract_text(image_path)

    print("\n===== EXTRACTED TEXT =====")

    if text:
        print(text)
    else:
        print("No text detected in the image.")

except Exception as e:
    print("OCR Error:", e)
