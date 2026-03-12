import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


def tavily_search(query):

    # Improve search query for fact-checking
    enhanced_query = f"{query} rumor fact check news is it true"

    results = client.search(
        query=enhanced_query,
        search_depth="advanced",
        max_results=8
    )

    return results["results"]