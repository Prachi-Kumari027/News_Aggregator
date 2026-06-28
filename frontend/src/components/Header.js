import React, { useState } from 'react';
import styles from './Header.module.css';

const SearchIcon = () => (
  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
    <circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>
  </svg>
);

const Header = ({ onSearch, loading }) => {
  const [query, setQuery] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    onSearch(query.trim());
  };

  const handleClear = () => {
    setQuery('');
    onSearch('');
  };

  return (
    <header className={styles.header}>
      <div className={styles.inner}>
        <div className={styles.brand}>
          <span className={styles.dot} aria-hidden="true" />
          <span className={styles.wordmark}>NewsCluster</span>
          <span className={styles.tagline}>AI-powered topic discovery</span>
        </div>

        <form className={styles.searchForm} onSubmit={handleSubmit}>
          <div className={styles.searchBox}>
            <SearchIcon />
            <input
              className={styles.input}
              type="text"
              placeholder="Search topics, events, keywords…"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              disabled={loading}
            />
            {query && (
              <button
                type="button"
                className={styles.clearBtn}
                onClick={handleClear}
                aria-label="Clear search"
              >
                ✕
              </button>
            )}
          </div>
          <button className={styles.searchBtn} type="submit" disabled={loading}>
            {loading ? 'Clustering…' : 'Search'}
          </button>
        </form>
      </div>
    </header>
  );
};

export default Header;