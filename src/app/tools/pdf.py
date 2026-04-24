from app.core.pdf import extract_pdf_text
from langchain.tools import tool


@tool
async def read_pdf(path: str) -> str:
    '''
    Read a PDF file and return its text content.
    '''
    
    return extract_pdf_text(path)