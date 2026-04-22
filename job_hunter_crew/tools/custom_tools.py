from crewai.tools import tool
from duckduckgo_search import DDGS
from bs4 import BeautifulSoup
import requests

@tool("Search Jobs Online")
def search_jobs(query: str) -> str:
    """Searches the web for job postings based on a query."""
    with DDGS() as ddgs:
        results = list(ddgs.text(f"job postings {query}", max_results=10))
    
    if not results:
        return "No jobs found."
    
    formatted_results = "\n\n".join(
        [f"Title: {res.get('title')}\nLink: {res.get('href')}\nSnippet: {res.get('body')}" for res in results]
    )
    return formatted_results

@tool("Scrape Job Description")
def scrape_job_description(url: str) -> str:
    """Scrapes the text content from a given job posting URL to get the full job description."""
    try:
        response = requests.get(url, timeout=10, headers={'User-Agent': 'Mozilla/5.0'})
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.extract()
            
        text = soup.get_text(separator=' ', strip=True)
        return text[:5000]  # Limit to avoid token overflow
    except Exception as e:
        return f"Failed to scrape {url}: {e}"
