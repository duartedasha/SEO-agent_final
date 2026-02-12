# Fetching contents of our website and parse contents
from langchain.tools import tool
from bs4 import BeautifulSoup
import requests

@tool
def fetch_website_content(website_url : str) -> str:
    """Fetch and extract text content from a website.
    
    Args:
        website_url: The target website URL
    
    Returns:
        Extracted text content and metadata from the page
    """
    try:
        # To avoid bot detection, we use headers
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }

        response = requests.get(website_url, headers = headers, timeout = 10)
        response.raise_for_status() # incase of errors, jump to except code

        # Parse HTML content and extract the text
        soup = BeautifulSoup(response.content, "html.parser")

        # Remove extra junk from HTML code
        for script in soup(["script", "style"]):
            script.decompose

        # Organize the content
        text = soup.get_text(separator = " ", strip = True)

        # Metadata extraction process
        meta_description = soup.find("meta", attrs={"name": "description"})
        meta_keywords = soup.find("meta", attrs={"name": "keywords"})
        title = soup.find("title")
        h1_tags = soup.find_all("h1")

        # Generating summary of the content extracted
        content_summary = f"""
Website : {website_url}
Title : {title.string if title else 'Not found'}
Meta Description : {meta_description.get('content') if meta_description else 'Not found'}
Meta Keywords: {meta_keywords.get('content') if meta_keywords else 'Not found'}
H1 Tags : {[h1.get_text() for h1 in h1_tags]}

Main Content = (first 2000 chars):
{text[:2000]}
"""
        return content_summary
    
    except Exception as e:
        return f"Error fetching website : {str(e)}"