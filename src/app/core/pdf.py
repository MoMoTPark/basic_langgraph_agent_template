from pypdf import PdfReader


def extract_pdf_text(path: str) -> str:
    reader = PdfReader(path)

    text_parts = []

    for page in reader.pages:
        text = page.extract_text()
        if text:
            text_parts.append(text)
    
    return "\n\n".join(text_parts).strip()