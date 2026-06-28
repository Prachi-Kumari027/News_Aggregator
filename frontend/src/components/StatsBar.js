import React from 'react';
import styles from './StatsBar.module.css';

const CLUSTER_COLORS = [
  '#6b8fe0', '#60c090', '#e09040', '#c070d0',
  '#e05a3a', '#50b8c8', '#d0a040', '#80b060'
];

const StatsBar = ({ data, onClusterSelect }) => {
  if (!data) return null;
  const { clusters, total_articles, n_clusters } = data;

  return (
    <div className={styles.bar}>
      <div className={styles.stats}>
        <div className={styles.stat}>
          <span className={styles.statNum}>{total_articles}</span>
          <span className={styles.statLabel}>articles</span>
        </div>
        <div className={styles.divider} />
        <div className={styles.stat}>
          <span className={styles.statNum}>{n_clusters}</span>
          <span className={styles.statLabel}>topics found</span>
        </div>
        <div className={styles.divider} />
        <div className={styles.stat}>
          <span className={styles.statNum}>K-Means</span>
          <span className={styles.statLabel}>algorithm</span>
        </div>
      </div>

      <div className={styles.distribution}>
        {clusters.map((cluster, i) => {
          const pct = ((cluster.articles.length / total_articles) * 100).toFixed(0);
          const color = CLUSTER_COLORS[i % CLUSTER_COLORS.length];
          return (
            <div
              key={cluster.id}
              className={styles.segment}
              style={{ flex: cluster.articles.length, background: color }}
              title={`${cluster.label}: ${cluster.articles.length} articles (${pct}%)`}
              onClick={() => onClusterSelect(cluster.id)}
            />
          );
        })}
      </div>

      <div className={styles.legend}>
        {clusters.map((cluster, i) => (
          <button
            key={cluster.id}
            className={styles.legendItem}
            onClick={() => onClusterSelect(cluster.id)}
          >
            <span
              className={styles.legendDot}
              style={{ background: CLUSTER_COLORS[i % CLUSTER_COLORS.length] }}
            />
            <span className={styles.legendLabel}>{cluster.label}</span>
            <span className={styles.legendCount}>{cluster.articles.length}</span>
          </button>
        ))}
      </div>
    </div>
  );
};

export default StatsBar;