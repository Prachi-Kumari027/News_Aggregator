from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv
import os
from news_fetcher import fetch_news
from clusterer import cluster_articles

load_dotenv()

app = Flask(__name__)
CORS(app)

@app.route('/api/news', methods=['GET'])
def get_news():
    """
    Fetch and cluster news articles.
    Query params:
      - q: search keyword (default: 'technology')
      - n_clusters: number of topic clusters (default: 5)
      - page_size: number of articles to fetch (default: 40)
    """
    query = request.args.get('q', 'technology OR science OR world OR business OR sports')
    n_clusters = int(request.args.get('n_clusters', 5))
    page_size = min(int(request.args.get('page_size', 40)), 100)

    articles = fetch_news(query, page_size)

    if not articles:
        return jsonify({'error': 'Could not fetch articles. Check your API key.'}), 500

    if len(articles) < n_clusters:
        n_clusters = max(2, len(articles) // 2)

    clustered = cluster_articles(articles, n_clusters)
    return jsonify(clustered)


@app.route('/api/search', methods=['GET'])
def search_news():
    """
    Search news by keyword.
    Query params:
      - q: required search keyword
      - n_clusters: number of clusters (default: 4)
    """
    query = request.args.get('q', '')
    if not query:
        return jsonify({'error': 'Query parameter q is required'}), 400

    n_clusters = int(request.args.get('n_clusters', 4))
    articles = fetch_news(query, 30)

    if not articles:
        return jsonify({'error': 'No articles found for this query.'}), 404

    if len(articles) < n_clusters:
        n_clusters = max(2, len(articles) // 2)

    clustered = cluster_articles(articles, n_clusters)
    return jsonify(clustered)


@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'api_key_set': bool(os.getenv('NEWS_API_KEY'))})


if __name__ == '__main__':
    app.run(debug=True, port=5000)