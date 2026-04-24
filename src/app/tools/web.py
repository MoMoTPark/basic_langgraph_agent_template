from langchain.tools import tool
from app.core.scraper import get_webpage
from app.core.websearch import ddgs_search


@tool
async def read_webpage(url: str) -> str:
    '''
    Fetch and return clean readable text from a webpage.
    '''
    return await get_webpage(url)

@tool
async def perform_websearch(query: str) -> list[dict[str, str]]:
    '''
    Perform a web search return the top 10 results.
    Returned URLs can be used with `read_webpage` tool to fetch content.
    '''
    return await ddgs_search(query)