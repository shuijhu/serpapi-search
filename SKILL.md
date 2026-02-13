---
name: serpapi-search
description: Google and Bing search using SerpApi. Use when performing web searches, retrieving search results, getting structured SERP data, or needing real-time search results with location targeting.
---

# SerpApi Search

A specialized skill for Google and Bing search engine results using SerpApi.

## Quick Start

Search Google:

```python
search_google("machine learning tutorials")
```

Search with location:

```python
search_google("coffee shops", location="New York, NY")
```

Search Bing:

```python
search_bing("latest AI news")
```

## API Configuration

Set your SerpApi key in environment variable:

```bash
set SERPAPI_KEY=your_api_key_here
```

Or pass directly to functions:

```python
results = search_google(query, api_key="YOUR_KEY")
```

**Note:** The skill requires `SERPAPI_KEY` environment variable to be set before use.

## Available Functions

### search_google(query, location=None, language="en", num=10, type="search", device="desktop", api_key=None, zero_trace=False)

Search Google using SerpApi.

**Parameters:**
- `query`: Search query string
- `location`: Location targeting (e.g., "New York, NY" or "United States")
- `language`: Language code (default: "en")
- `num`: Number of results (default: 10)
- `type`: Search type (search, images, news, videos)
- `device`: Device type (desktop, mobile, tablet)
- `api_key`: SerpApi key (defaults to environment variable)
- `zero_trace`: Enable ZeroTrace mode (no data stored)

**Returns:** Dictionary with search results, metadata, and structured data.

### search_bing(query, location=None, language="en", num=10, api_key=None, zero_trace=False)

Search Bing using SerpApi.

**Parameters:**
- `query`: Search query string
- `location`: Location targeting
- `language`: Language code
- `num`: Number of results
- `api_key`: SerpApi key
- `zero_trace`: Enable ZeroTrace mode

**Returns:** Bing search results.

### get_images(query, num=10, api_key=None, zero_trace=False)

Search for images.

**Parameters:**
- `query`: Image search query
- `num`: Number of results
- `api_key`: SerpApi key
- `zero_trace`: Enable ZeroTrace mode

**Returns:** Image search results.

### get_news(query, num=10, language="en", api_key=None, zero_trace=False)

Search for news results.

**Parameters:**
- `query`: News search query
- `num`: Number of results
- `language`: Language code
- `api_key`: SerpApi key
- `zero_trace`: Enable ZeroTrace mode

**Returns:** News search results.

### get_videos(query, num=10, api_key=None, zero_trace=False)

Search for videos.

**Parameters:**
- `query`: Video search query
- `num`: Number of results
- `api_key`: SerpApi key
- `zero_trace`: Enable ZeroTrace mode

**Returns:** Video search results.

## Search Result Structure

Results include:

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

### Basic Search

```python
results = search_google("python tutorial")
for result in results.get('organic_results', [])[:5]:
    print(f"{result['title']}")
    print(f"{result['link']}")
```

### Local Search

```python
results = search_google("coffee", location="Austin, Texas")
for result in results.get('local_results', []):
    print(f"{result['title']} - {result.get('address', '')}")
```

### News Search

```python
results = search_google("AI breakthrough", type="news")
for article in results.get('news_results', []):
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

### Domain Filtering

```python
# Search specific domains
search_google("machine learning", domains=["arxiv.org", "github.com"])
```

### Location Codes

Use country codes for geo-targeting:
- "United States" or "us"
- "United Kingdom" or "uk"
- "China" or "cn"
- See [locations API](https://serpapi.com/locations-api) for full list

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
- 400: Bad request (invalid parameters)
- 401: Unauthorized (invalid API key)
- 429: Rate limit exceeded
- 500: Server error

## API Documentation

See [references/API.md](references/API.md) for detailed API documentation.
