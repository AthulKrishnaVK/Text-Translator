from malayalam_ocr import extract_malayalam_text

image_path = "sample_inputs/malayalam.jpg"

text = extract_malayalam_text(image_path)

print("\nExtracted Malayalam Text:")
print(text)