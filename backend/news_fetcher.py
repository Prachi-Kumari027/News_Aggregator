import requests
import os
from datetime import datetime, timedelta


NEWS_API_KEY = os.getenv('NEWS_API_KEY')
BASE_URL = 'https://newsapi.org/v2/everything'
TOP_HEADLINES_URL = 'https://newsapi.org/v2/top-headlines'


def fetch_news(query: str, page_size: int = 40) -> list[dict]:
    """
    Fetch news articles from NewsAPI.
    Falls back to top headlines if everything endpoint returns few results.
    Returns a list of cleaned article dicts.
    """
    if not NEWS_API_KEY:
        print("WARNING: NEWS_API_KEY not set. Returning mock data.")
        return _mock_articles()

    from_date = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')

    params = {
        'q': query,
        'pageSize': page_size,
        'language': 'en',
        'sortBy': 'publishedAt',
        'from': from_date,
        'apiKey': NEWS_API_KEY,
    }

    try:
        resp = requests.get(BASE_URL, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        articles = data.get('articles', [])

        if len(articles) < 10:
            articles = _fetch_top_headlines(page_size)

        return _clean_articles(articles)

    except requests.exceptions.RequestException as e:
        print(f"Error fetching news: {e}")
        return _mock_articles()


def _fetch_top_headlines(page_size: int) -> list[dict]:
    params = {
        'pageSize': page_size,
        'language': 'en',
        'apiKey': NEWS_API_KEY,
    }
    try:
        resp = requests.get(TOP_HEADLINES_URL, params=params, timeout=10)
        resp.raise_for_status()
        return resp.json().get('articles', [])
    except Exception:
        return []


def _clean_articles(articles: list[dict]) -> list[dict]:
    cleaned = []
    for a in articles:
        title = a.get('title') or ''
        description = a.get('description') or ''
        content = a.get('content') or ''

        if not title or title == '[Removed]':
            continue

        cleaned.append({
            'title': title,
            'description': description,
            'content': content[:300] if content else description,
            'url': a.get('url', ''),
            'image': a.get('urlToImage', ''),
            'source': (a.get('source') or {}).get('name', 'Unknown'),
            'publishedAt': a.get('publishedAt', ''),
            'author': a.get('author', ''),
        })
    return cleaned


def _mock_articles() -> list[dict]:
    """
    Returns mock articles for development when no API key is set.
    Covers multiple topics so clustering is meaningful.
    """
    return [
        {
            "title": "AI Revolutionizes Drug Discovery with New Machine Learning Models",
            "description": "Scientists use deep learning to predict protein folding and accelerate pharmaceutical research.",
            "content": "Artificial intelligence is transforming how researchers discover new drugs and treatments.",
            "url": "https://example.com/ai-drug-discovery",
            "image": "",
            "source": "Tech Daily",
            "publishedAt": "2024-06-01T10:00:00Z",
            "author": "Jane Smith"
        },
        {
            "title": "Stock Markets Surge as Inflation Data Comes in Lower Than Expected",
            "description": "Wall Street rallied on positive economic indicators. S&P 500 hits new highs.",
            "content": "Global stock markets experienced significant gains as new inflation data showed cooling prices.",
            "url": "https://example.com/markets-surge",
            "image": "",
            "source": "Financial Times",
            "publishedAt": "2024-06-01T11:00:00Z",
            "author": "John Doe"
        },
        {
            "title": "GPT-5 Released with Unprecedented Reasoning Capabilities",
            "description": "OpenAI launches its latest model showing human-level performance on multiple benchmarks.",
            "content": "The latest AI model from OpenAI demonstrates remarkable improvements in mathematical reasoning.",
            "url": "https://example.com/gpt5",
            "image": "",
            "source": "Wired",
            "publishedAt": "2024-06-01T12:00:00Z",
            "author": "Alice Johnson"
        },
        {
            "title": "Climate Change: Arctic Ice Reaches Record Low Levels This Summer",
            "description": "Satellite data confirms unprecedented melting of polar ice caps, raising sea levels worldwide.",
            "content": "Scientists report the Arctic ice sheet has shrunk to its smallest recorded size in history.",
            "url": "https://example.com/arctic-ice",
            "image": "",
            "source": "Nature",
            "publishedAt": "2024-06-01T13:00:00Z",
            "author": "Bob Climate"
        },
        {
            "title": "Premier League: Manchester City Wins Third Consecutive Title",
            "description": "City clinches the championship with two games to spare in a dominant season.",
            "content": "Manchester City have been crowned Premier League champions for the third year running.",
            "url": "https://example.com/man-city",
            "image": "",
            "source": "BBC Sport",
            "publishedAt": "2024-06-01T14:00:00Z",
            "author": "Sports Reporter"
        },
        {
            "title": "Federal Reserve Keeps Interest Rates Steady Amid Economic Uncertainty",
            "description": "The Fed holds rates at 5.25% while monitoring employment and inflation data.",
            "content": "The Federal Reserve voted unanimously to keep benchmark interest rates unchanged at its latest meeting.",
            "url": "https://example.com/fed-rates",
            "image": "",
            "source": "Bloomberg",
            "publishedAt": "2024-06-01T15:00:00Z",
            "author": "Finance Writer"
        },
        {
            "title": "New Electric Vehicle Battery Promises 600 Mile Range on Single Charge",
            "description": "Startup claims breakthrough solid-state battery technology ready for mass production.",
            "content": "A Silicon Valley startup has announced a solid-state battery that could revolutionize electric vehicles.",
            "url": "https://example.com/ev-battery",
            "image": "",
            "source": "Electrek",
            "publishedAt": "2024-06-01T16:00:00Z",
            "author": "EV Reporter"
        },
        {
            "title": "NASA's Mars Rover Discovers Evidence of Ancient Water Channels",
            "description": "Perseverance finds rock formations suggesting a vast river system existed 3 billion years ago.",
            "content": "NASA scientists have announced exciting new findings from the Perseverance Mars rover.",
            "url": "https://example.com/mars-water",
            "image": "",
            "source": "Space.com",
            "publishedAt": "2024-06-01T17:00:00Z",
            "author": "Space Writer"
        },
        {
            "title": "Olympic Games 2024: Team USA Tops Medal Tally in Swimming",
            "description": "American swimmers dominate the pool with record-breaking performances in Paris.",
            "content": "United States athletes dominated the swimming events at the Paris Olympics.",
            "url": "https://example.com/olympics",
            "image": "",
            "source": "ESPN",
            "publishedAt": "2024-06-01T18:00:00Z",
            "author": "Sports Desk"
        },
        {
            "title": "Renewable Energy Now Powers 40% of Global Electricity, Report Says",
            "description": "Wind and solar capacity grows faster than expected, outpacing fossil fuels.",
            "content": "A landmark new report shows renewable energy sources now account for 40% of global electricity generation.",
            "url": "https://example.com/renewable-energy",
            "image": "",
            "source": "Guardian",
            "publishedAt": "2024-06-01T19:00:00Z",
            "author": "Green Reporter"
        },
        {
            "title": "Tech Giants Face New Antitrust Scrutiny from European Regulators",
            "description": "EU opens investigations into Google, Apple and Meta under new Digital Markets Act.",
            "content": "European regulators have launched fresh antitrust probes into major technology companies.",
            "url": "https://example.com/eu-antitrust",
            "image": "",
            "source": "Reuters",
            "publishedAt": "2024-06-01T20:00:00Z",
            "author": "Policy Writer"
        },
        {
            "title": "New Study Links Ultra-Processed Foods to Increased Risk of Depression",
            "description": "Research involving 300,000 participants shows strong correlation between diet and mental health.",
            "content": "A comprehensive study published in JAMA has found a significant link between ultra-processed food consumption and depression.",
            "url": "https://example.com/food-depression",
            "image": "",
            "source": "Health News",
            "publishedAt": "2024-06-01T21:00:00Z",
            "author": "Medical Correspondent"
        },
        {
            "title": "SpaceX Starship Successfully Completes Fourth Test Flight",
            "description": "Massive rocket achieves full re-entry and controlled splashdown in historic milestone.",
            "content": "SpaceX's Starship completed its fourth integrated flight test with unprecedented success.",
            "url": "https://example.com/starship",
            "image": "",
            "source": "Space News",
            "publishedAt": "2024-06-02T09:00:00Z",
            "author": "Rocket Reporter"
        },
        {
            "title": "Cryptocurrency Bitcoin Hits $80,000 as Institutional Adoption Grows",
            "description": "Major banks and pension funds now hold Bitcoin, driving prices to new highs.",
            "content": "Bitcoin's price surged past $80,000 as institutional adoption accelerated across Wall Street.",
            "url": "https://example.com/bitcoin",
            "image": "",
            "source": "CoinDesk",
            "publishedAt": "2024-06-02T10:00:00Z",
            "author": "Crypto Writer"
        },
        {
            "title": "Wimbledon 2024: Carlos Alcaraz Defends Title in Five Set Classic",
            "description": "The Spanish champion defeats Djokovic in an epic final lasting nearly five hours.",
            "content": "Carlos Alcaraz won the Wimbledon men's singles title for the second consecutive year.",
            "url": "https://example.com/wimbledon",
            "image": "",
            "source": "BBC Tennis",
            "publishedAt": "2024-06-02T11:00:00Z",
            "author": "Tennis Correspondent"
        },
        {
            "title": "Scientists Develop Biodegradable Plastic from Seaweed",
            "description": "New material decomposes in six weeks without toxic residue, could replace petroleum plastics.",
            "content": "Researchers have created a fully biodegradable plastic alternative made from seaweed extracts.",
            "url": "https://example.com/seaweed-plastic",
            "image": "",
            "source": "Science Today",
            "publishedAt": "2024-06-02T12:00:00Z",
            "author": "Science Desk"
        },
        {
            "title": "Global Chip Shortage Eases as TSMC Ramps Up Production in Arizona",
            "description": "New semiconductor fabs coming online could end three-year supply crisis by 2025.",
            "content": "The global semiconductor shortage that has plagued industries for three years may finally be easing.",
            "url": "https://example.com/chip-shortage",
            "image": "",
            "source": "Semiconductor Times",
            "publishedAt": "2024-06-02T13:00:00Z",
            "author": "Tech Reporter"
        },
        {
            "title": "World Cup 2026: Lionel Messi Confirms He Will Play for Argentina",
            "description": "The eight-time Ballon d'Or winner will lead Argentina's title defense in North America.",
            "content": "Lionel Messi has confirmed his participation in the 2026 FIFA World Cup.",
            "url": "https://example.com/messi-worldcup",
            "image": "",
            "source": "FIFA News",
            "publishedAt": "2024-06-02T14:00:00Z",
            "author": "Football Writer"
        },
        {
            "title": "Mental Health Crisis Among Teenagers Linked to Social Media Usage",
            "description": "Landmark study of 1 million teens shows strong correlation with anxiety and Instagram use.",
            "content": "A comprehensive longitudinal study has found strong links between social media use and teen mental health.",
            "url": "https://example.com/teen-mental-health",
            "image": "",
            "source": "Psychology Today",
            "publishedAt": "2024-06-02T15:00:00Z",
            "author": "Health Reporter"
        },
        {
            "title": "Amazon Announces 50,000 New Warehouse Jobs Amid Automation Push",
            "description": "Company expands workforce despite deploying 750,000 robots across its facilities.",
            "content": "Amazon has announced plans to hire 50,000 additional warehouse workers.",
            "url": "https://example.com/amazon-jobs",
            "image": "",
            "source": "Business Insider",
            "publishedAt": "2024-06-02T16:00:00Z",
            "author": "Business Desk"
        },
    ]