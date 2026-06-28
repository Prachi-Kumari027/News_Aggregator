# NewsCluster — AI News Aggregator with Topic Clustering

A full-stack web app that fetches news articles and automatically groups them into topics using **TF-IDF vectorization + K-Means clustering** (unsupervised machine learning).

**Stack:** React (frontend) · Flask + scikit-learn (backend) · NewsAPI

---

## How it works (the ML part)

1. **Fetch** — Pull 40 articles from NewsAPI
2. **Vectorize** — Convert article text (title + description + content) into TF-IDF feature vectors. Each article becomes a vector of word importance scores.
3. **Cluster** — Run K-Means on those vectors. Articles with similar vocabulary cluster together.
4. **Label** — Auto-label each cluster by matching its top keywords against known topic categories.
5. **Rank** — Sort articles within each cluster by cosine similarity to their cluster center.

This is **unsupervised ML** — no labels needed, the algorithm discovers the structure itself.

---

## Prerequisites

Make sure these are installed on your system:

| Tool | Version | Check |
|------|---------|-------|
| Python | 3.10+ | `python --version` |
| Node.js | 18+ | `node --version` |
| npm | 9+ | `npm --version` |
| pip | latest | `pip --version` |

---

## Step 1 — Get a FREE NewsAPI key (2 minutes)

1. Go to **https://newsapi.org/register**
2. Sign up with your email — it's free
3. Copy your API key from the dashboard
4. **Note:** The free tier gives 100 requests/day. The app also works WITHOUT an API key using 20 built-in mock articles.

---

## Step 2 — Clone / set up the project

If you cloned from GitHub:
```bash
git clone <your-repo-url>
cd news-aggregator
```

Or just navigate to the project folder you downloaded.

---

## Step 3 — Set up the Backend

### 3a. Open a terminal in the `backend/` folder:
```bash
cd backend
```

### 3b. Create a virtual environment:
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### 3c. Install Python dependencies:
```bash
pip install -r requirements.txt
```

This installs Flask, scikit-learn, numpy, requests, etc.

### 3d. Create your `.env` file:
```bash
# Windows
copy .env.example .env

# Mac/Linux
cp .env.example .env
```

Now open `.env` in any text editor and paste your API key:
```
NEWS_API_KEY=paste_your_key_here_without_quotes
FLASK_ENV=development
FLASK_DEBUG=True
```

**No API key?** Leave `NEWS_API_KEY=your_newsapi_key_here` as-is — the app will use mock articles automatically.

### 3e. Run the backend:
```bash
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

**Test it works:** Open http://localhost:5000/api/health in your browser. You should see:
```json
{"status": "ok", "api_key_set": true}
```

---

## Step 4 — Set up the Frontend

### 4a. Open a NEW terminal (keep the backend running) and go to `frontend/`:
```bash
cd frontend
```

### 4b. Install Node dependencies:
```bash
npm install
```

This takes 1-2 minutes.

### 4c. Run the React dev server:
```bash
npm start
```

Your browser should automatically open **http://localhost:3000**

---

## What you'll see

- **Header** with search bar
- **Sidebar** showing discovered topic clusters with colored dots
- **Stats bar** with article distribution visualization
- **Article grid** organized by topic with expandable sections
- First article in each cluster is "featured" (larger card)

---

## Using the app

| Action | How |
|--------|-----|
| Load trending news | App loads automatically on startup |
| Search a topic | Type in the search bar → press Enter or click Search |
| Filter by cluster | Click any topic in the sidebar |
| Show all | Click "All Topics" in sidebar |
| Collapse a section | Click the cluster heading |
| Change cluster count | Modify `n_clusters` in `backend/app.py` or `frontend/src/App.js` |

---

## API Endpoints

The backend exposes these REST endpoints:

### `GET /api/health`
Check if backend is running.

### `GET /api/news`
Fetch and cluster trending news.

Query params:
- `n_clusters` — number of topic groups (default: 5)
- `page_size` — articles to fetch (default: 40, max: 100)

Example: `http://localhost:5000/api/news?n_clusters=6`

### `GET /api/search?q=keyword`
Search and cluster news by keyword.

Query params:
- `q` — search term (required)
- `n_clusters` — default: 4

Example: `http://localhost:5000/api/search?q=artificial+intelligence&n_clusters=4`

---

## Project Structure

```
news-aggregator/
├── backend/
│   ├── app.py              ← Flask server, API routes
│   ├── news_fetcher.py     ← Fetches from NewsAPI, returns clean dicts
│   ├── clusterer.py        ← TF-IDF + KMeans + auto-labeling (ML core)
│   ├── requirements.txt    ← Python packages
│   └── .env.example        ← Template for environment variables
│
└── frontend/
    ├── public/
    │   └── index.html
    └── src/
        ├── App.js              ← Root component, state management
        ├── App.module.css
        ├── index.js
        ├── index.css           ← Global CSS variables & reset
        ├── components/
        │   ├── Header.js           ← Top nav + search bar
        │   ├── Header.module.css
        │   ├── Sidebar.js          ← Cluster navigation panel
        │   ├── Sidebar.module.css
        │   ├── ClusterSection.js   ← One topic section with article grid
        │   ├── ClusterSection.module.css
        │   ├── ArticleCard.js      ← Individual article card
        │   ├── ArticleCard.module.css
        │   ├── StatsBar.js         ← Summary stats + distribution bar
        │   ├── StatsBar.module.css
        │   ├── LoadingState.js     ← Loading skeleton
        │   ├── LoadingState.module.css
        │   ├── ErrorState.js       ← Error display with fix tips
        │   └── ErrorState.module.css
        ├── hooks/
        │   └── useNews.js          ← Custom React hook for API calls
        └── utils/
            └── api.js              ← Axios API client
```

---

## Understanding the ML Code

Open `backend/clusterer.py` — this is the heart of the project:

```python
# Step 1: Convert text to numbers (TF-IDF)
vectorizer = TfidfVectorizer(max_features=3000, stop_words='english', ngram_range=(1, 2))
tfidf_matrix = vectorizer.fit_transform(corpus)
# Each row = one article, each column = one word/phrase
# Values = TF-IDF score (how important that word is for that article)

# Step 2: Find clusters (KMeans)
kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)
labels = kmeans.fit_predict(tfidf_matrix)
# labels = [0, 2, 1, 0, 3, ...] — which cluster each article belongs to

# Step 3: Rank articles by how central they are to their cluster
similarities = cosine_similarity(cluster_articles, cluster_center)
# Higher score = more representative of the topic
```

**TF-IDF** = Term Frequency × Inverse Document Frequency
- High score if a word appears often in THIS article but rarely across ALL articles
- "election" in a politics article → high score. "the" everywhere → low score.

**K-Means** = iteratively assigns points to their nearest centroid and recomputes centroids until stable.

---

## Stretch Goals (to improve your project)

### Beginner
- [ ] Add a "Save article" bookmark feature using localStorage
- [ ] Add a dark/light mode toggle
- [ ] Show the article author name on cards
- [ ] Add a "Top Sources" section showing which outlets appear most

### Intermediate
- [ ] Try different numbers of clusters (add a slider in the UI)
- [ ] Add a Trend Chart showing how many articles per day using Chart.js
- [ ] Implement article deduplication (same story from multiple sources)
- [ ] Add pagination so users can load more articles
- [ ] Cache API responses in the backend to avoid hitting rate limits

### Advanced
- [ ] Replace K-Means with LDA (Latent Dirichlet Allocation) for better topic modeling
- [ ] Use sentence-transformers (BERT embeddings) instead of TF-IDF for smarter clustering
- [ ] Store articles in SQLite with Flask-SQLAlchemy for history
- [ ] Add a "trending keywords" word cloud visualization
- [ ] Deploy backend to Render.com and frontend to Vercel (both free)

---

## Deploying for Free

### Backend → Render.com
1. Push your code to GitHub
2. Go to render.com → New Web Service
3. Connect your repo, select `backend/` as root
4. Build command: `pip install -r requirements.txt`
5. Start command: `gunicorn app:app`
6. Add `NEWS_API_KEY` in Environment Variables

### Frontend → Vercel
1. Go to vercel.com → New Project
2. Connect your repo, select `frontend/` as root
3. Add environment variable: `REACT_APP_API_URL=https://your-render-url.onrender.com`
4. Deploy — done!

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` with venv activated |
| `CORS error` in browser | Make sure backend is running and flask-cors is installed |
| `No articles` / empty page | Check API key in `.env`; app uses mock data without one |
| Port 5000 already in use | `kill -9 $(lsof -ti:5000)` on Mac/Linux |
| Port 3000 already in use | React will ask to use 3001 — press Y |
| `Cannot read property of null` | Backend may have returned an error — check backend terminal |

---

## Technologies Used

| Layer | Technology | Why |
|-------|-----------|-----|
| Frontend | React 18 | Component-based, industry standard |
| Styling | CSS Modules | Scoped styles, no conflicts |
| HTTP Client | Axios | Better than fetch, handles errors well |
| Backend | Flask | Lightweight Python web framework |
| ML Vectorizer | TF-IDF (scikit-learn) | Converts text to numeric vectors |
| ML Clusterer | K-Means (scikit-learn) | Groups similar articles together |
| News Source | NewsAPI.org | Free tier, 100 req/day |
| Fonts | Google Fonts (Inter + Playfair Display) | Clean editorial look |

---

## License

MIT — free to use, modify, and submit as your project.