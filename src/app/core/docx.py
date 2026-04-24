import docx


def extract_docx_text(path: str) -> str:
    doc = docx.Document(path)
    full_text = [paragraph.text for paragraph in doc.paragraphs if paragraph.text.strip()]

    return '\n\n'.join(full_text)