import pytesseract
from PIL import Image

# Set Tesseract executable path
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

def extract_malayalam_text(image_path):
    image = Image.open(image_path)

    extracted_text = pytesseract.image_to_string(
        image,
        lang="mal"
    )

    return extracted_text.strip()