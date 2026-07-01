"""
Reads uploaded PDF files.
"""

from pypdf import PdfReader


def extract_pdf_text(pdf_path):

    try:

        reader = PdfReader(pdf_path)

        text = "" # empty string

        for page in reader.pages: # for each page i.e. document


            page_text = page.extract_text() # extracting text

            if page_text:

                text += page_text + "\n" # and concatenating text in the text string

        return text

    except Exception as e:

        print(e)

        return ""