from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import re


# Topic label keywords used to auto-name clusters
TOPIC_KEYWORDS = {
    'Technology': ['ai', 'tech', 'software', 'computer', 'digital', 'cyber', 'robot', 'chip', 'semiconductor', 'machine learning', 'algorithm'],
    'Science': ['scientist', 'research', 'study', 'nasa', 'space', 'climate', 'environment', 'biology', 'chemistry', 'physics', 'discovery'],
    'Business & Finance': ['market', 'stock', 'economy', 'finance', 'investment', 'bank', 'trade', 'gdp', 'inflation', 'fed', 'bitcoin', 'crypto'],
    'Sports': ['football', 'soccer', 'basketball', 'tennis', 'olympic', 'championship', 'league', 'tournament', 'athlete', 'sport', 'match', 'win'],
    'Health': ['health', 'medical', 'hospital', 'disease', 'vaccine', 'drug', 'mental', 'cancer', 'treatment', 'patient', 'diet', 'fitness'],
    'Politics & World': ['government', 'election', 'president', 'minister', 'policy', 'war', 'military', 'nation', 'parliament', 'political', 'diplomacy'],
    'Entertainment': ['movie', 'music', 'celebrity', 'film', 'award', 'actor', 'singer', 'album', 'tv', 'show', 'hollywood', 'artist'],
    'Environment': ['climate', 'renewable', 'solar', 'wind', 'energy', 'pollution', 'carbon', 'fossil', 'green', 'sustainable', 'ocean', 'arctic'],
}


def _preprocess(text: str) -> str:
    text = text.lower()
    text = re.sub(r'[^a-z\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def _label_cluster(keywords: list[str]) -> str:
    """
    Given top keywords of a cluster, find the best matching topic label.
    """
    keyword_str = ' '.join(keywords).lower()
    best_label = 'General'
    best_score = 0

    for label, topic_words in TOPIC_KEYWORDS.items():
        score = sum(1 for w in topic_words if w in keyword_str)
        if score > best_score:
            best_score = score
            best_label = label

    return best_label


def cluster_articles(articles: list[dict], n_clusters: int = 5) -> dict:
    """
    Cluster articles using TF-IDF vectorization + KMeans.
    Returns a dict with cluster info and articles.
    """
    # Build text corpus from title + description + content
    corpus = []
    for a in articles:
        text = f"{a.get('title', '')} {a.get('description', '')} {a.get('content', '')}"
        corpus.append(_preprocess(text))

    # TF-IDF vectorization
    vectorizer = TfidfVectorizer(
        max_features=3000,
        stop_words='english',
        ngram_range=(1, 2),
        min_df=1,
        max_df=0.95,
    )
    tfidf_matrix = vectorizer.fit_transform(corpus)
    feature_names = vectorizer.get_feature_names_out()

    # KMeans clustering
    kmeans = KMeans(
        n_clusters=n_clusters,
        random_state=42,
        n_init=10,
        max_iter=300,
    )
    labels = kmeans.fit_predict(tfidf_matrix)

    # Get top keywords per cluster
    cluster_centers = kmeans.cluster_centers_
    cluster_info = {}

    for cluster_id in range(n_clusters):
        top_indices = cluster_centers[cluster_id].argsort()[-15:][::-1]
        top_keywords = [feature_names[i] for i in top_indices]
        cluster_label = _label_cluster(top_keywords)

        cluster_info[cluster_id] = {
            'id': cluster_id,
            'label': cluster_label,
            'keywords': top_keywords[:8],
            'articles': []
        }

    # Assign articles to their cluster
    for i, article in enumerate(articles):
        cluster_id = int(labels[i])
        cluster_info[cluster_id]['articles'].append(article)

    # Sort articles within each cluster by relevance to cluster center
    for cluster_id, info in cluster_info.items():
        cluster_articles_indices = [i for i, l in enumerate(labels) if l == cluster_id]
        if cluster_articles_indices:
            cluster_matrix = tfidf_matrix[cluster_articles_indices]
            center = cluster_centers[cluster_id].reshape(1, -1)
            similarities = cosine_similarity(cluster_matrix, center).flatten()

            # Sort articles by similarity descending
            sorted_pairs = sorted(
                zip(info['articles'], similarities.tolist()),
                key=lambda x: x[1],
                reverse=True
            )
            info['articles'] = [a for a, _ in sorted_pairs]
            info['relevance_scores'] = [round(s, 3) for _, s in sorted_pairs]

    # Remove empty clusters and sort by article count
    non_empty = {k: v for k, v in cluster_info.items() if v['articles']}
    sorted_clusters = sorted(non_empty.values(), key=lambda c: len(c['articles']), reverse=True)

    # Deduplicate cluster labels (if two clusters get the same label, add number)
    seen_labels = {}
    for cluster in sorted_clusters:
        label = cluster['label']
        if label in seen_labels:
            seen_labels[label] += 1
            cluster['label'] = f"{label} {seen_labels[label]}"
        else:
            seen_labels[label] = 1

    return {
        'total_articles': len(articles),
        'n_clusters': len(sorted_clusters),
        'clusters': sorted_clusters
    }