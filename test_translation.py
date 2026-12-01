
from translation import translate_text


# Malayalam test
malayalam_text = "എനിക്ക് ഇന്ന് കോളേജിൽ പോകണം."

malayalam_result = translate_text(
    malayalam_text,
    "Malayalam"
)

print("\nMALAYALAM TRANSLATION")
print("Original:", malayalam_text)
print("English:", malayalam_result)


# Hindi test
hindi_text = "मुझे आज कॉलेज जाना है।"

hindi_result = translate_text(
    hindi_text,
    "Hindi"
)

print("\nHINDI TRANSLATION")
print("Original:", hindi_text)
print("English:", hindi_result)
