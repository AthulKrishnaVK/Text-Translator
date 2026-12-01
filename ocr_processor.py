
import easyocr

# Hindi only - Malayalam is not supported by EasyOCR
reader = easyocr.Reader(['hi'], gpu=False)


def extract_text(image_path):

    results = reader.readtext(image_path)

    extracted_text = []

    for result in results:
        extracted_text.append(result[1])

    return " ".join(extracted_text)
