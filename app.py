
# from translator import translate_text
# from language_detector import detect_language

# print("MALAYALAM / HINDI TO ENGLISH TRANSLATOR")

# text = input("\nEnter Malayalam or Hindi text: ")

# # Automatically detect language
# language = detect_language(text)

# if language is None:

#     print("\nUnable to identify the language.")
#     print("Please enter Malayalam or Hindi text.")

# else:

#     print("\nDetected Language:", language)

#     # Translate into English
#     translation = translate_text(text, language)

#     print("\nEnglish Translation:")
#     print(translation)



import streamlit as st

from translator import translate_text
from language_detector import detect_language
from image_translator import translate_image


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="IndicTranslate",
    page_icon="🌐",
    layout="wide"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.main {
    background-color: #f7f8fc;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.hero {
    background: linear-gradient(120deg, #172554, #334e8c);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 38px;
}

.hero p {
    color: #dbeafe;
    font-size: 16px;
}

.result-box {
    background-color: #7fa98b;
    padding: 20px;
    border-radius: 12px;
    border-left: 5px solid #16a34a;
}

.small-label {
    color: #64748b;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>Translator</h1>
    <p>
        Malayalam and Hindi to English Translation
        using Multilingual Neural Machine Translation
    </p>
</div>
""", unsafe_allow_html=True)


st.markdown(
    "Translate regional language text into English "
    "using the M2M100 multilingual translation model."
)


# ---------------- TABS ----------------

text_tab, image_tab = st.tabs(
    [" Text Translation", " Image Translation"]
)


# ==================================================
# TEXT TRANSLATION
# ==================================================

with text_tab:

    st.subheader("Text Translation")

    user_text = st.text_area(
        "Enter Malayalam or Hindi text",
        height=150,
        placeholder="Type your sentence or paragraph here..."
    )

    if st.button("Translate Text", key="text_translate"):

        if not user_text.strip():

            st.warning("Please enter some text.")

        else:

            language = detect_language(user_text)

            if language is None:

                st.error(
                    "Unable to detect Malayalam or Hindi text."
                )

            else:

                with st.spinner("Translating..."):

                    translation = translate_text(
                        user_text,
                        language
                    )

                st.success(f"Detected Language: {language}")

                st.markdown("### English Translation")

                st.markdown(
                    f'<div class="result-box">{translation}</div>',
                    unsafe_allow_html=True
                )


# ==================================================
# IMAGE TRANSLATION
# ==================================================

with image_tab:

    st.subheader("Image Translation")

    st.info(
        "Currently supports Hindi image text only."
    )

    uploaded_file = st.file_uploader(
        "Upload a Hindi image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        st.image(
            uploaded_file,
            caption="Uploaded Image",
            width=450
        )

        if st.button("Extract and Translate", key="image_translate"):

            with st.spinner("Extracting text and translating..."):

                try:

                    # Save uploaded image temporarily
                    with open("uploaded_image.jpg", "wb") as f:
                        f.write(uploaded_file.getbuffer())

                    # OCR + Translation
                    extracted_text, translated_text = translate_image(
                        "uploaded_image.jpg"
                    )

                    if not extracted_text.strip():

                        st.warning("No text detected in the image.")

                    else:

                        st.markdown("### Extracted Hindi Text")

                        st.text_area(
                            "OCR Output",
                            value=extracted_text,
                            height=150
                        )

                        st.markdown("### English Translation")

                        st.markdown(
                            f'<div class="result-box">{translated_text}</div>',
                            unsafe_allow_html=True
                        )

                except Exception as e:

                    st.error(f"Processing error: {e}")


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "IndicTranslate | Powered by M2M100 418M and EasyOCR"
)
