
import streamlit as st

from translator import translate_text
from language_detector import detect_language
from image_translator import translate_image
import pytesseract
import tempfile
import os
import html
import tempfile
import os
import html

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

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
                    f'<div class="result-box">'
                    f'{html.escape(translation)}'
                    f'</div>',
                    unsafe_allow_html=True
                )


# ==================================================
# IMAGE TRANSLATION
# ==================================================

# ==================================================
# IMAGE TRANSLATION
# ==================================================

with image_tab:

    st.subheader("Image Translation")

    st.info(
        "Upload a Malayalam or Hindi image. "
        "The system automatically detects the language."
    )

    uploaded_file = st.file_uploader(
        "Upload an image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        st.image(
            uploaded_file,
            caption="Uploaded Image",
            width=450
        )

        if st.button(
            "Extract and Translate",
            key="image_translate"
        ):

            temp_path = None

            try:

                # Save uploaded image temporarily
                extension = os.path.splitext(
                    uploaded_file.name
                )[1]

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=extension
                ) as temp_file:

                    temp_file.write(
                        uploaded_file.getbuffer()
                    )

                    temp_path = temp_file.name

                # Automatic OCR, detection and translation
                with st.spinner(
                    "Detecting language, extracting text and translating..."
                ):

                    detected_language, extracted_text, translated_text = (
                        translate_image(temp_path)
                    )

                if detected_language is None:

                    st.warning(
                        "Unable to detect Malayalam or Hindi text. "
                        "Please upload a clearer image."
                    )

                else:

                    st.success(
                        f"Detected Language: {detected_language}"
                    )

                    st.markdown(
                        f"### Extracted {detected_language} Text"
                    )

                    st.text_area(
                        "OCR Output",
                        value=extracted_text,
                        height=150
                    )

                    st.markdown("### English Translation")

                    st.markdown(
                        f'<div class="result-box">'
                        f'{html.escape(translated_text)}'
                        f'</div>',
                        unsafe_allow_html=True
                    )

            except Exception as e:

                st.error(f"Processing error: {e}")

            finally:

                if temp_path and os.path.exists(temp_path):
                    os.remove(temp_path)


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "IndicTranslate | Powered by M2M100 418M, EasyOCR and Tesseract OCR"
)
