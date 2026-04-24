from app.core.docx import extract_docx_text
from langchain.tools import tool


@tool
async def read_docx(path: str) -> str:
    '''
    Read .docx files and return content as plain text.
    '''

    return extract_docx_text(path)
