# from ocr_processor import extract_text
# from malayalam_ocr import extract_malayalam_text
# from translator import translate_text


# def translate_image(image_path, source_language):

#     # Extract text according to selected language
#     if source_language == "Hindi":
#         extracted_text = extract_text(image_path)

#     elif source_language == "Malayalam":
#         extracted_text = extract_malayalam_text(image_path)

#     else:
#         raise ValueError("Unsupported language")

#     # Check whether OCR extracted anything
#     if not extracted_text.strip():
#         return "", ""

#     # Translate extracted text into English
#     translated_text = translate_text(
#         extracted_text,
#         source_language
#     )

#     return extracted_text, translated_text


import re

from ocr_processor import extract_text
from malayalam_ocr import extract_malayalam_text
from translator import translate_text


def translate_image(image_path):

    hindi_text = extract_text(image_path)
    malayalam_text = extract_malayalam_text(image_path)

    hindi_count = len(
        re.findall(r"[\u0900-\u097F]", hindi_text)
    )

    malayalam_count = len(
        re.findall(r"[\u0D00-\u0D7F]", malayalam_text)
    )

    if malayalam_count > hindi_count and malayalam_count > 0:

        detected_language = "Malayalam"
        extracted_text = malayalam_text

    elif hindi_count > malayalam_count and hindi_count > 0:

        detected_language = "Hindi"
        extracted_text = hindi_text

    else:
        return None, "", ""

    translated_text = translate_text(
        extracted_text,
        detected_language
    )

    return detected_language, extracted_text, translated_text