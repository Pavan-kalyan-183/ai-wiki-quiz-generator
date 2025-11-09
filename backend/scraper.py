import requests
from bs4 import BeautifulSoup

def scrape_wikipedia(url: str):
    """
    Scrape a Wikipedia article and return (title, cleaned_text)
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
    }

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Get article title
    title_tag = soup.find("h1", {"id": "firstHeading"})
    title = title_tag.text if title_tag else "Untitled"

    # Get main content
    content_div = soup.find("div", {"id": "mw-content-text"})
    paragraphs = content_div.find_all("p") if content_div else []

    # Combine and clean text
    text = " ".join([p.get_text().strip() for p in paragraphs if p.get_text().strip()])

    return title, text
