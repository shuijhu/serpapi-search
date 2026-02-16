# SerpApi Search

Google and Bing search engine results using SerpApi for OpenClaw.

## Overview

This skill provides powerful search capabilities for Google and Bing, enabling OpenClaw agents to:

- Search Google and Bing with advanced filtering
- Retrieve structured SERP (Search Engine Results Page) data
- Target searches by location, language, and device
- Access images, news, videos, and more
- Support real-time search results with location targeting

## Features

- **Multi-Engine Support**: Google and Bing search
- **Location Targeting**: Geo-specific search results
- **Device Targeting**: Desktop, mobile, tablet
- **Rich Result Types**: Web, images, news, videos
- **Privacy Mode**: ZeroTrace option for privacy-sensitive searches
- **Structured Data**: JSON responses with metadata

## Installation

This skill is designed for use with OpenClaw. Ensure it's in your skills directory.

### Requirements

```bash
pip install -r requirements.txt
```

### API Key

Get your SerpApi key at https://serpapi.com/

Set the environment variable:

```bash
# Linux/Mac
export SERPAPI_KEY=your_api_key_here

# Windows
set SERPAPI_KEY=your_api_key_here
```

## Usage

### Basic Search

```python
from serpapi_search import search_google

results = search_google("machine learning tutorials")
```

### Search with Location

```python
search_google("coffee shops", location="New York, NY")
```

### Search Bing

```python
from serpapi_search import search_bing

search_bing("latest AI news")
```

### Search Images

```python
from serpapi_search import get_images

images = get_images("python logo", num=5)
```

### Search News

```python
from serpapi_search import get_news

news = get_news("artificial intelligence", num=10)
```

### Search Videos

```python
from serpapi_search import get_videos

videos = get_videos("python tutorial", num=5)
```

## API Reference

### search_google(query, location=None, language="en", num=10, type="search", device="desktop", api_key=None, zero_trace=False)

Search Google using SerpApi.

**Parameters:**
- `query` (str): Search query string
- `location` (str, optional): Location targeting (e.g., "New York, NY")
- `language` (str, optional): Language code (default: "en")
- `num` (int, optional): Number of results (default: 10)
- `type` (str, optional): Search type - "search", "images", "news", "videos"
- `device` (str, optional): Device type - "desktop", "mobile", "tablet"
- `api_key` (str, optional): SerpApi key (defaults to environment variable)
- `zero_trace` (bool, optional): Enable ZeroTrace mode (no data stored)

**Returns:** Dictionary with search results and metadata

### search_bing(query, location=None, language="en", num=10, api_key=None, zero_trace=False)

Search Bing using SerpApi.

**Parameters:**
- `query` (str): Search query string
- `location` (str, optional): Location targeting
- `language` (str, optional): Language code (default: "en")
- `num` (int, optional): Number of results (default: 10)
- `api_key` (str, optional): SerpApi key
- `zero_trace` (bool, optional): Enable ZeroTrace mode

**Returns:** Bing search results

### get_images(query, num=10, api_key=None, zero_trace=False)

Search for images.

**Parameters:**
- `query` (str): Image search query
- `num` (int, optional): Number of results (default: 10)
- `api_key` (str, optional): SerpApi key
- `zero_trace` (bool, optional): Enable ZeroTrace mode

**Returns:** Image search results

### get_news(query, num=10, language="en", api_key=None, zero_trace=False)

Search for news results.

**Parameters:**
- `query` (str): News search query
- `num` (int, optional): Number of results (default: 10)
- `language` (str, optional): Language code (default: "en")
- `api_key` (str, optional): SerpApi key
- `zero_trace` (bool, optional): Enable ZeroTrace mode

**Returns:** News search results

### get_videos(query, num=10, api_key=None, zero_trace=False)

Search for videos.

**Parameters:**
- `query` (str): Video search query
- `num` (int, optional): Number of results (default: 10)
- `api_key` (str, optional): SerpApi key
- `zero_trace` (bool, optional): Enable ZeroTrace mode

**Returns:** Video search results

## Result Structure

Search results include:

```json
{
  "organic_results": [
    {
      "position": 1,
      "title": "Page Title",
      "link": "https://example.com/page",
      "snippet": "Page description...",
      "thumbnail": "https://..."
    }
  ],
  "knowledge_graph": {
    "title": "Entity name",
    "type": "Knowledge Graph type",
    "description": "Entity description"
  },
  "related_questions": [
    {"question": "Related question"}
  ]
}
```

## Example Workflows

### Extract Top 5 Results

```python
results = search_google("python tutorial")
for result in results.get('organic_results', [])[:5]:
    print(f"{result['title']}")
    print(f"{result['link']}")
```

### Local Business Search

```python
results = search_google("coffee", location="Austin, Texas")
for result in results.get('local_results', []):
    print(f"{result['title']} - {result.get('address', '')}")
```

### News Aggregation

```python
results = search_google("AI breakthrough", type="news")
for article in results.get('news_results', [])[:10]:
    print(f"{article['title']}")
    print(f"Source: {article.get('source', '')}")
```

### Export Results to JSON

```python
import json

results = search_google("climate change")
with open('search_results.json', 'w') as f:
    json.dump(results, f, indent=2)
```

## Advanced Features

### ZeroTrace Mode

Enable for privacy-focused searches (no data stored on SerpApi servers):

```python
search_google("query", zero_trace=True)
```

### Device Targeting

- Desktop (default): `device="desktop"`
- Mobile: `device="mobile"`
- Tablet: `device="tablet"`

### Location Codes

Use country codes for geo-targeting:
- "United States" or "us"
- "United Kingdom" or "uk"
- "China" or "cn"
- See [SerpApi Locations API](https://serpapi.com/locations-api) for full list

## Best Practices

- Use specific, targeted queries for better results
- Limit to 10-20 results for faster response
- Use location targeting for local business searches
- Check rate limits: 250-30,000 searches/month (free tier)
- Enable ZeroTrace for privacy-sensitive searches

## API Limits

### Free Tier
- 250 searches per month
- 50 successful searches per hour guaranteed

### Paid Tiers
- Developer: 5,000 searches per month, 1,000/hour
- Starter: 15,000 searches per month, 3,000/hour
- See https://serpapi.com/pricing for details

## Error Handling

Common HTTP status codes:
- `400`: Bad request (invalid parameters)
- `401`: Unauthorized (invalid API key)
- `429`: Rate limit exceeded
- `500`: Server error

## Documentation

- [SerpApi Documentation](https://serpapi.com/)
- [Locations API](https://serpapi.com/locations-api)
- [Pricing](https://serpapi.com/pricing)

## License

This skill is part of OpenClaw and follows its license.

## Contributing

Contributions welcome! Please feel free to submit a Pull Request.
