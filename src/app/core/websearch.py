from ddgs import DDGS


async def ddgs_search(query: str):
    return DDGS().text(query)