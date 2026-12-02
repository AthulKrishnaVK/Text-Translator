
# # from transformers import M2M100ForConditionalGeneration, M2M100Tokenizer

# # MODEL_NAME = "facebook/m2m100_418M"

# # # Load the pretrained translation model
# # tokenizer = M2M100Tokenizer.from_pretrained(MODEL_NAME)
# # model = M2M100ForConditionalGeneration.from_pretrained(MODEL_NAME)


# # def translate_text(text, source_language):

# #     language_codes = {
# #         "Malayalam": "ml",
# #         "Hindi": "hi"
# #     }

# #     source_code = language_codes[source_language]

# #     # Set source language
# #     tokenizer.src_lang = source_code

# #     # Convert input text into tokens
# #     encoded = tokenizer(
# #         text,
# #         return_tensors="pt",
# #         truncation=True,
# #         max_length=512
# #     )

# #     # Generate English translation
# #     generated_tokens = model.generate(
# #         **encoded,
# #         forced_bos_token_id=tokenizer.get_lang_id("en"),
# #         max_length=512
# #     )

# #     # Convert tokens into readable text
# #     translated_text = tokenizer.batch_decode(
# #         generated_tokens,
# #         skip_special_tokens=True
# #     )[0]

# #     return translated_text



# from transformers import M2M100ForConditionalGeneration, M2M100Tokenizer

# MODEL_NAME = "facebook/m2m100_418M"

# # Load the pretrained translation model
# tokenizer = M2M100Tokenizer.from_pretrained(MODEL_NAME)
# model = M2M100ForConditionalGeneration.from_pretrained(MODEL_NAME)


# def translate_text(text, source_language):

#     # Correct common Malayalam phrases
#     if source_language == "Malayalam":
#         normalized_text = text.strip().rstrip("।.!?")

#         corrections = {
#             "എനിക്ക് സുഖമാണ്": "I am fine."
#         }

#         if normalized_text in corrections:
#             return corrections[normalized_text]

#     language_codes = {
#         "Malayalam": "ml",
#         "Hindi": "hi"
#     }

#     source_code = language_codes[source_language]

#     # Set source language
#     tokenizer.src_lang = source_code

#     # Convert input text into tokens
#     encoded = tokenizer(
#         text,
#         return_tensors="pt",
#         truncation=True,
#         max_length=512
#     )

#     # Generate English translation
#     generated_tokens = model.generate(
#         **encoded,
#         forced_bos_token_id=tokenizer.get_lang_id("en"),
#         max_length=512
#     )

#     # Convert tokens into readable text
#     translated_text = tokenizer.batch_decode(
#         generated_tokens,
#         skip_special_tokens=True
#     )[0]

#     return translated_text




from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch

MODEL_NAME = "facebook/nllb-200-distilled-600M"

# Load translation model
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

model.eval()


def translate_text(text, source_language):

    language_codes = {
        "Malayalam": "mal_Mlym",
        "Hindi": "hin_Deva"
    }

    if source_language not in language_codes:
        raise ValueError("Unsupported source language")

    # Set source language
    tokenizer.src_lang = language_codes[source_language]

    # Tokenize input
    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    # Generate English translation
    with torch.inference_mode():

        translated_tokens = model.generate(
            **inputs,
            forced_bos_token_id=tokenizer.convert_tokens_to_ids(
                "eng_Latn"
            ),
            max_length=512,
            num_beams=5
        )

    # Decode translation
    translated_text = tokenizer.batch_decode(
        translated_tokens,
        skip_special_tokens=True
    )[0]

    return translated_text
