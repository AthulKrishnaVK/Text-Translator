
# IndicTranslate – Malayalam & Hindi to English Translator

## About the Project

IndicTranslate is an NLP-based translation application that translates Malayalam and Hindi text into English using the M2M100 multilingual neural machine translation model.

It also supports Hindi text extraction from uploaded images using EasyOCR.

## Features

- Malayalam to English text translation
- Hindi to English text translation
- Automatic language detection
- Hindi image text extraction using OCR
- OCR-based Hindi to English translation
- Interactive Streamlit interface

## Technologies Used

- Python
- Hugging Face Transformers
- M2M100 (418M)
- PyTorch
- EasyOCR
- Streamlit
- Pillow
- OpenCV

## Installation

1. Clone the repository:

   git clone YOUR_REPOSITORY_URL

2. Navigate to the project directory:

   cd Translator

3. Create a virtual environment:

   python -m venv venv

4. Activate it:

   venv\Scripts\activate

5. Install dependencies:

   pip install -r requirements.txt

## Run the Application

streamlit run app.py

## Supported Translation

- Malayalam → English (text input)
- Hindi → English (text input)
- Hindi → English (image input)

## Translation Model

facebook/m2m100_418M

## Project Status

Under Development.
