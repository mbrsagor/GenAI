import os
from langchain_nimble import NimbleSearchTool
from langchain.tools import tool
from dotenv import load_dotenv

load_dotenv()

NIMBLE_API_KEY = os.getenv("NIMBLE_API_KEY")


search_tool = NimbleSearchTool(
    api_key=NIMBLE_API_KEY,
    k = 5,
    deep_search = True,
    parsing_type = "markdown",
)


@tool
def google_search(query: str) -> str:
    
    """
    Search anything on google for real time information.
    Args:
        query (str): User search query for google search.
    return - result from google search
    """
    
    resp = search_tool.invoke({"query": query})
    return resp


@tool
def weather_tool(city: str) -> str:
    """
    Search weather information for a given city.
    Args:
        city (str): City name to search weather information.
    return - result from google search for weather information
    """
    query = f"Weather in {city}"
    resp = search_tool.invoke({"query": query})
    return resp


ALL_TOOLS = [google_search, weather_tool]
