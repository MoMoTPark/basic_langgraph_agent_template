import asyncio
from curl_cffi import requests
from readability import Document
from bs4 import BeautifulSoup


async def fetch_static(url: str) -> str:
    def _fetch():
        response = requests.get(url, impersonate="firefox144", timeout=10)
        response.raise_for_status()

        return response.text
    return await asyncio.to_thread(_fetch)

def extract_content(html: str) -> str:
    doc = Document(html)
    summary_html = doc.summary()

    soup = BeautifulSoup(summary_html, "html.parser")

    return soup.get_text(separator="\n").strip()

async def fetch_with_playwright(url: str) -> str:
    from playwright.async_api import async_playwright

    async with async_playwright() as p:
        browser = await p.firefox.launch(headless=True)
        page = await browser.new_page()
        await page.goto(url, timeout=15000)

        content = await page.content()
        await browser.close()
        
        return content

async def get_webpage(url: str) -> str:
    try:
        html = await fetch_static(url)
        text = extract_content(html)
        return text
    
    except Exception:
        print("Warning! - falling back to playwright")
        pass
    
    html = await fetch_with_playwright(url)
    text = extract_content(html)

    return text