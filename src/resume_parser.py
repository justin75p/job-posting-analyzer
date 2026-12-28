from pypdf import PdfReader


def extract_text_from_pdf(pdf_path):
    # Reads a PDF file and returns all text as a string
    reader = PdfReader(pdf_path)

    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"

    return text