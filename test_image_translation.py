from image_translator import translate_image

print("IMAGE TRANSLATOR")
print("1. Malayalam")
print("2. Hindi")

choice = input("Select language (1 or 2): ")

if choice == "1":
    language = "Malayalam"
    image_path = "sample_inputs/malayalam.jpg"

elif choice == "2":
    language = "Hindi"
    image_path = "sample_inputs/hindi.jpg"

else:
    print("Invalid choice")
    exit()

extracted_text, translated_text = translate_image(
    image_path,
    language
)

print("\nExtracted Text:")
print(extracted_text)

print("\nEnglish Translation:")
print(translated_text)