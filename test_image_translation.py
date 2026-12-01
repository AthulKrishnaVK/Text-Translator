
from image_translator import translate_image

print("\n===== HINDI IMAGE TRANSLATOR =====")

image_path = input("\nEnter Hindi image path: ").strip()

try:

    extracted_text, translated_text = translate_image(image_path)

    print("\n===== EXTRACTED HINDI TEXT =====")
    print(extracted_text)

    print("\n===== ENGLISH TRANSLATION =====")
    print(translated_text)

except Exception as e:

    print("\nError:", e)
