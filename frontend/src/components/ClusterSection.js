import React, { useState } from 'react';
import ArticleCard from './ArticleCard';
import styles from './ClusterSection.module.css';

const CLUSTER_COLORS = [
  '#6b8fe0', '#60c090', '#e09040', '#c070d0',
  '#e05a3a', '#50b8c8', '#d0a040', '#80b060'
];

const ClusterSection = ({ cluster, colorIndex, defaultExpanded = true }) => {
  const [expanded, setExpanded] = useState(defaultExpanded);
  const color = CLUSTER_COLORS[colorIndex % CLUSTER_COLORS.length];
  const articles = cluster.articles || [];

  return (
    <section className={styles.section} id={`cluster-${cluster.id}`}>
      <div className={styles.header} onClick={() => setExpanded(!expanded)}>
        <div className={styles.headerLeft}>
          <div className={styles.colorBar} style={{ background: color }} />
          <div>
            <h2 className={styles.clusterName} style={{ color }}>
              {cluster.label}
            </h2>
            <div className={styles.keywords}>
              {cluster.keywords?.slice(0, 6).join(' · ')}
            </div>
          </div>
        </div>
        <div className={styles.headerRight}>
          <span className={styles.articleCount}>
            {articles.length} {articles.length === 1 ? 'article' : 'articles'}
          </span>
          <button
            className={styles.toggleBtn}
            aria-label={expanded ? 'Collapse section' : 'Expand section'}
            aria-expanded={expanded}
          >
            <svg
              width="16" height="16" viewBox="0 0 24 24"
              fill="none" stroke="currentColor" strokeWidth="2"
              strokeLinecap="round" strokeLinejoin="round"
              style={{ transform: expanded ? 'rotate(180deg)' : 'none', transition: 'transform 0.2s' }}
            >
              <polyline points="6 9 12 15 18 9" />
            </svg>
          </button>
        </div>
      </div>

      {expanded && (
        <div className={styles.grid}>
          {articles.map((article, i) => (
            <ArticleCard
              key={article.url || i}
              article={article}
              clusterColor={color}
              clusterLabel={cluster.label}
              featured={i === 0 && articles.length >= 3}
            />
          ))}
        </div>
      )}
    </section>
  );
};

export default ClusterSection;