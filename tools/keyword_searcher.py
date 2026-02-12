import requests
from langchain.tools import tool
from config.settings import SERP_API_KEY


@tool
def search_keywords(website_url: str, keywords: list[str]) -> str:
    """Search for keyword rankings and SEO data using SerpAPI.
    
    Args:
        website_url: The target website URL
        keywords: List of keywords to check rankings for
    """
    results = []
    for keyword in keywords:
        try:
            response = requests.get(
                "https://google.serper.dev/search",
                headers={"X-API-KEY": SERP_API_KEY},
                params={
                    "q": f"{keyword}",
                    "num": 10
                }
            )
            data = response.json()
            
            # Check if website appears in search results
            ranking = None
            for idx, result in enumerate(data.get("organic", []), 1):
                if website_url.replace("https://", "").replace("http://", "") in result.get("link", ""):
                    ranking = idx
                    break
            
            results.append({
                "keyword": keyword,
                "ranking": ranking if ranking else "Not in top 10",
                "search_volume_indicator": data.get("searchParameters", {}).get("type", "Unknown")
            })
        except Exception as e:
            results.append({"keyword": keyword, "error": str(e)})
    
    return str(results)
