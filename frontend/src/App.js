import React, { useEffect, useState, useCallback } from 'react';
import Header from './components/Header';
import Sidebar from './components/Sidebar';
import ClusterSection from './components/ClusterSection';
import StatsBar from './components/StatsBar';
import LoadingState from './components/LoadingState';
import ErrorState from './components/ErrorState';
import { useNews } from './hooks/useNews';
import styles from './App.module.css';

function App() {
  const { data, loading, error, load } = useNews();
  const [activeCluster, setActiveCluster] = useState(null);
  const [searchQuery, setSearchQuery] = useState('');

  // Load on mount
  useEffect(() => {
    load('', 5);
  }, [load]);

  const handleSearch = useCallback((query) => {
    setSearchQuery(query);
    setActiveCluster(null);
    load(query, 5);
  }, [load]);

  const handleClusterSelect = useCallback((clusterId) => {
    setActiveCluster(clusterId);
    // Scroll to the cluster section
    if (clusterId !== null) {
      const el = document.getElementById(`cluster-${clusterId}`);
      if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    } else {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }
  }, []);

  const visibleClusters = data?.clusters
    ? activeCluster === null
      ? data.clusters
      : data.clusters.filter(c => c.id === activeCluster)
    : [];

  return (
    <div className={styles.app}>
      <Header onSearch={handleSearch} loading={loading} />

      <div className={styles.layout}>
        {/* Sidebar — only when data is loaded */}
        {data && !loading && (
          <Sidebar
            clusters={data.clusters}
            activeCluster={activeCluster}
            onSelect={handleClusterSelect}
            totalArticles={data.total_articles}
          />
        )}

        {/* Main content */}
        <main className={styles.main}>
          {searchQuery && data && !loading && (
            <div className={styles.searchContext}>
              Results for <strong>"{searchQuery}"</strong>
              <button className={styles.clearSearch} onClick={() => handleSearch('')}>
                Clear ×
              </button>
            </div>
          )}

          {loading && <LoadingState />}

          {error && !loading && (
            <ErrorState
              message={error}
              onRetry={() => load(searchQuery, 5)}
            />
          )}

          {data && !loading && !error && (
            <>
              <StatsBar data={data} onClusterSelect={handleClusterSelect} />
              {visibleClusters.map((cluster, i) => (
                <ClusterSection
                  key={cluster.id}
                  cluster={cluster}
                  colorIndex={data.clusters.indexOf(cluster)}
                  defaultExpanded={i < 3}
                />
              ))}
            </>
          )}
        </main>
      </div>

      <footer className={styles.footer}>
        <p>Built with React + Flask + scikit-learn · Powered by NewsAPI</p>
        <p className={styles.footerSub}>BTech CSE Project — News Aggregator with Topic Clustering</p>
      </footer>
    </div>
  );
}

export default App;