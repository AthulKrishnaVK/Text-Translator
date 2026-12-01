
from ocr_processor import extract_text
from translator import translate_text


def translate_image(image_path):

    # Step 1: Extract Hindi text from image
    extracted_text = extract_text(image_path)

    if not extracted_text.strip():
        return "", ""

    # Step 2: Translate extracted Hindi text
    translated_text = translate_text(
        extracted_text,
        "Hindi"
    )

    return extracted_text, translated_text
