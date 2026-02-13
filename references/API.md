# SerpApi Documentation

## API Endpoint

Base URL: `https://serpapi.com/search`

## Authentication

Include your API key as a query parameter:

```
api_key=YOUR_API_KEY
```

## Supported Search Engines

| Engine | Parameter | Description |
|--------|------------|-------------|
| Google | `engine=google` | Default search engine |
| Bing | `engine=bing` | Microsoft Bing search |
| Yahoo | `engine=yahoo` | Yahoo search |
| DuckDuckGo | `engine=duckduckgo` | Privacy-focused search |

## Common Parameters

### Required Parameters

| Parameter | Type | Description |
|------------|--------|-------------|
| `engine` | string | Search engine to use (google, bing, etc.) |
| `q` | string | Search query |
| `api_key` | string | Your SerpApi key |

### Optional Parameters

| Parameter | Type | Default | Description |
|------------|--------|----------|-------------|
| `location` | string | - | Location targeting (e.g., "New York, NY" or "United States") |
| `hl` | string | `en` | Language code (en, zh, es, fr, etc.) |
| `gl` | string | - | Country code (us, uk, cn, etc.) |
| `num` | integer | `10` | Number of results (1-100) |
| `device` | string | `desktop` | Device type (desktop, mobile, tablet) |
| `tbm` | string | - | Search type (isch=images, nws=news, vid=videos) |
| `zero_trace` | integer | - | Enable ZeroTrace mode (no data stored) |

## Search Types

### Web Search (Default)
```
GET /search?engine=google&q=python+programming
```

### Image Search
```
GET /search?engine=google&tbm=isch&q=cute+cats
```

### News Search
```
GET /search?engine=google&tbm=nws&q=AI+news
```

### Video Search
```
GET /search?engine=google&tbm=vid&q=tutorial+videos
```

### Shopping Search
```
GET /search?engine=google&tbm=shop&q=laptop
```

## Location Targeting

### City Level
```
location="Austin, Texas, United States"
location="New York, NY"
location="Shanghai, China"
```

### Country Level
```
location="United States"
location="China"
location="United Kingdom"
```

### Coordinates
```
location=40.7128,-74.0060  # New York City
```

### API for Locations
Use the locations API to find valid location strings:
```
https://serpapi.com/locations-api?q=Austin
```

## Response Format

```json
{
  "search_metadata": {
    "id": "search_id",
    "status": "Success",
    "total_time_taken": 1.23
  },
  "search_parameters": {
    "engine": "google",
    "q": "python programming",
    "hl": "en"
  },
  "organic_results": [
    {
      "position": 1,
      "title": "Python Tutorial - W3Schools",
      "link": "https://www.w3schools.com/python/",
      "snippet": "Python is a popular programming language...",
      "thumbnail": "https://..."
    }
  ],
  "knowledge_graph": {
    "title": "Python",
    "type": "Programming language",
    "description": "Python is an interpreted...",
    "image": "https://..."
  },
  "related_questions": [
    {"question": "How do I install Python?"},
    {"question": "What is Python used for?"}
  ],
  "news_results": [
    {
      "title": "Python 4.0 Released",
      "link": "https://...",
      "source": "Tech News",
      "date": "2 days ago"
    }
  ],
  "images_results": [
    {
      "title": "Python Logo",
      "original": "https://...",
      "thumbnail": "https://..."
    }
  ]
}
```

## Structured Data Types

### Knowledge Graph
Rich information about entities:
- `title`: Entity name
- `type`: Entity type (Person, Organization, etc.)
- `description`: Entity description
- `image`: Entity image
- `website`: Official website

### Related Questions
"People also ask" questions with answers:
- `question`: Related question
- `snippet`: Answer snippet
- `title`: Source page title
- `link`: Source URL

### Local Results
Location-based business listings:
- `title`: Business name
- `address`: Street address
- `phone`: Phone number
- `rating`: Average rating
- `reviews`: Number of reviews
- `gps_coordinates`: Latitude/longitude

## Rate Limits

### Free Tier
- 250 searches per month
- 50 successful searches per hour guaranteed

### Developer Tier
- 5,000 searches per month
- 1,000 searches per hour guaranteed

### Starter Tier
- 15,000 searches per month
- 3,000 searches per hour guaranteed

See https://serpapi.com/pricing for details

## Response Headers

Monitor rate limits with headers:
- `X-RateLimit-Limit`: Total limit
- `X-RateLimit-Remaining`: Remaining searches
- `X-RateLimit-Reset`: Reset time

## HTTP Status Codes

| Code | Meaning |
|-------|---------|
| 200 | Success |
| 400 | Bad request (invalid parameters) |
| 401 | Unauthorized (invalid API key) |
| 429 | Rate limit exceeded |
| 500 | Server error |

## Python Integration Example

```python
import requests

url = "https://serpapi.com/search"
params = {
    'engine': 'google',
    'q': 'python programming',
    'api_key': 'YOUR_API_KEY',
    'hl': 'en',
    'num': 10
}

response = requests.get(url, params=params)
results = response.json()

# Process results
for result in results.get('organic_results', []):
    print(result['title'])
    print(result['link'])
```

## curl Examples

### Basic Search
```bash
curl "https://serpapi.com/search?engine=google&q=python+programming&api_key=YOUR_KEY"
```

### Location Search
```bash
curl "https://serpapi.com/search?engine=google&q=coffee+shops&location=Austin,+Texas&api_key=YOUR_KEY"
```

### Image Search
```bash
curl "https://serpapi.com/search?engine=google&tbm=isch&q=cats&api_key=YOUR_KEY"
```

## Additional Resources

- Official Docs: https://serpapi.com/search-api
- API Playground: https://serpapi.com/playground
- Pricing: https://serpapi.com/pricing
- Locations API: https://serpapi.com/locations-api
- ZeroTrace Docs: https://serpapi.com/features/zero-trace
