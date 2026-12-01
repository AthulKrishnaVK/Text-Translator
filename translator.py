
from transformers import M2M100ForConditionalGeneration, M2M100Tokenizer

MODEL_NAME = "facebook/m2m100_418M"

# Load the pretrained translation model
tokenizer = M2M100Tokenizer.from_pretrained(MODEL_NAME)
model = M2M100ForConditionalGeneration.from_pretrained(MODEL_NAME)


def translate_text(text, source_language):

    language_codes = {
        "Malayalam": "ml",
        "Hindi": "hi"
    }

    source_code = language_codes[source_language]

    # Set source language
    tokenizer.src_lang = source_code

    # Convert input text into tokens
    encoded = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    # Generate English translation
    generated_tokens = model.generate(
        **encoded,
        forced_bos_token_id=tokenizer.get_lang_id("en"),
        max_length=512
    )

    # Convert tokens into readable text
    translated_text = tokenizer.batch_decode(
        generated_tokens,
        skip_special_tokens=True
    )[0]

    return translated_text
