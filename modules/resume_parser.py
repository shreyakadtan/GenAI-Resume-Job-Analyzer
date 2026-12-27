
import pymupdf
import re

def extract_resume_text(pdf_path):

    document = pymupdf.open(pdf_path)

    extracted_text = ""

    for page in document:
        text = page.get_text()
        extracted_text += text + "\n"

    document.close()

    # Remove extra spaces
    extracted_text = re.sub(r'[ \t]+', ' ', extracted_text)

    # Remove excessive blank lines
    extracted_text = re.sub(r'\n{3,}', '\n\n', extracted_text)

    return extracted_text.strip()
