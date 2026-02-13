import requests
import json
from typing import List, Dict, Optional

SERPAPI_BASE_URL = "https://serpapi.com/search"

def get_api_key():
    """Get API key from environment variable."""
    import os
    key = os.environ.get('SERPAPI_KEY')
    if not key:
        raise ValueError(
            "SERPAPI_KEY environment variable not set. "
            "Set it with: set SERPAPI_KEY=your_api_key_here "
            "or pass api_key parameter to functions."
        )
    return key

def search_google(query: str, location: Optional[str] = None, language: str = "en",
                 num: int = 10, type: str = "search", device: str = "desktop",
                 api_key: str = None, zero_trace: bool = False) -> Dict:
    """
    Search Google using SerpApi.

    Args:
        query: Search query string
        location: Location targeting (e.g., "New York, NY" or "United States")
        language: Language code (default: "en")
        num: Number of results (default: 10)
        type: Search type (search, images, news, videos)
        device: Device type (desktop, mobile, tablet)
        api_key: SerpApi key (defaults to environment variable)
        zero_trace: Enable ZeroTrace mode (no data stored)

    Returns:
        Dictionary with search results, metadata, and structured data.
    """
    if api_key is None:
        api_key = get_api_key()

    params = {
        'engine': 'google',
        'q': query,
        'hl': language,
        'num': num,
        'device': device,
        'api_key': api_key
    }

    if location:
        params['location'] = location
    if type != "search":
        params['tbm'] = type  # images, news, videos, etc.
    if zero_trace:
        params['zero_trace'] = 1

    try:
        response = requests.get(SERPAPI_BASE_URL, params=params, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error searching Google: {e}")
        return {}

def search_bing(query: str, location: Optional[str] = None, language: str = "en",
               num: int = 10, api_key: str = None, zero_trace: bool = False) -> Dict:
    """
    Search Bing using SerpApi.

    Args:
        query: Search query string
        location: Location targeting
        language: Language code
        num: Number of results
        api_key: SerpApi key
        zero_trace: Enable ZeroTrace mode

    Returns:
        Bing search results
    """
    if api_key is None:
        api_key = get_api_key()

    params = {
        'engine': 'bing',
        'q': query,
        'hl': language,
        'count': num,
        'api_key': api_key
    }

    if location:
        params['location'] = location
    if zero_trace:
        params['zero_trace'] = 1

    try:
        response = requests.get(SERPAPI_BASE_URL, params=params, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error searching Bing: {e}")
        return {}

def get_images(query: str, num: int = 10, api_key: str = None,
               zero_trace: bool = False) -> Dict:
    """
    Search for images using Google.

    Args:
        query: Image search query
        num: Number of results
        api_key: SerpApi key
        zero_trace: Enable ZeroTrace mode

    Returns:
        Image search results
    """
    if api_key is None:
        api_key = get_api_key()

    params = {
        'engine': 'google',
        'q': query,
        'tbm': 'isch',
        'num': num,
        'api_key': api_key
    }

    if zero_trace:
        params['zero_trace'] = 1

    try:
        response = requests.get(SERPAPI_BASE_URL, params=params, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error searching images: {e}")
        return {}

def get_news(query: str, num: int = 10, language: str = "en",
             api_key: str = None, zero_trace: bool = False) -> Dict:
    """
    Search for news results using Google.

    Args:
        query: News search query
        num: Number of results
        language: Language code
        api_key: SerpApi key
        zero_trace: Enable ZeroTrace mode

    Returns:
        News search results
    """
    if api_key is None:
        api_key = get_api_key()

    params = {
        'engine': 'google',
        'q': query,
        'tbm': 'nws',
        'num': num,
        'hl': language,
        'api_key': api_key
    }

    if zero_trace:
        params['zero_trace'] = 1

    try:
        response = requests.get(SERPAPI_BASE_URL, params=params, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error searching news: {e}")
        return {}

def get_videos(query: str, num: int = 10, api_key: str = None,
              zero_trace: bool = False) -> Dict:
    """
    Search for videos using Google.

    Args:
        query: Video search query
        num: Number of results
        api_key: SerpApi key
        zero_trace: Enable ZeroTrace mode

    Returns:
        Video search results
    """
    if api_key is None:
        api_key = get_api_key()

    params = {
        'engine': 'google',
        'q': query,
        'tbm': 'vid',
        'num': num,
        'api_key': api_key
    }

    if zero_trace:
        params['zero_trace'] = 1

    try:
        response = requests.get(SERPAPI_BASE_URL, params=params, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error searching videos: {e}")
        return {}

def export_results(results: Dict, filename: str = "search_results.json") -> None:
    """
    Export search results to JSON file.
    """
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"Exported results to {filename}")

def print_results(results: Dict, limit: int = 5) -> None:
    """
    Print search results in a readable format.
    """
    organic = results.get('organic_results', [])[:limit]

    print(f"Found {len(organic)} results:")
    print()

    for i, result in enumerate(organic, 1):
        print(f"{i}. {result.get('title', 'No title')}")
        print(f"   {result.get('link', 'No link')}")
        snippet = result.get('snippet', '')
        if snippet:
            print(f"   {snippet[:100]}...")
        print()

    # Knowledge graph if available
    kg = results.get('knowledge_graph')
    if kg:
        print("\n[Knowledge Graph]")
        print(f"Type: {kg.get('type', 'N/A')}")
        print(f"{kg.get('title', 'N/A')}")
        if kg.get('description'):
            print(f"{kg.get('description', '')[:200]}...")
        print()

    # Related questions if available
    questions = results.get('related_questions', [])[:3]
    if questions:
        print("\n[Related Questions]")
        for q in questions:
            print(f"- {q.get('question', '')}")

if __name__ == '__main__':
    # Example usage
    print("=" * 60)
    print("SerpApi Search Test")
    print("=" * 60)
    print()

    # Basic search
    print("Testing Google search...")
    results = search_google("python programming", num=3)
    print_results(results)

    print("\n" + "=" * 60)
    print("Testing image search...")
    images = get_images("cat", num=3)
    image_results = images.get('images_results', [])
    print(f"Found {len(image_results)} images:")
    for img in image_results[:3]:
        print(f"- {img.get('title', 'N/A')}")
        print(f"  {img.get('original', 'No URL')}")

    print("\n" + "=" * 60)
    print("Testing news search...")
    news = get_news("AI technology", num=3)
    news_results = news.get('news_results', [])
    print(f"Found {len(news_results)} articles:")
    for article in news_results[:3]:
        print(f"- {article.get('title', 'N/A')}")
        print(f"  {article.get('source', 'N/A')} - {article.get('date', 'N/A')}")

    # Export to JSON
    export_results(results, "test_search_results.json")
