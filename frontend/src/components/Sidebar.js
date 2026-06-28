import React from 'react';
import styles from './Sidebar.module.css';

const CLUSTER_COLORS = ['--c0', '--c1', '--c2', '--c3', '--c4', '--c5', '--c6', '--c7'];

const Sidebar = ({ clusters, activeCluster, onSelect, totalArticles }) => {
  if (!clusters || clusters.length === 0) return null;

  return (
    <aside className={styles.sidebar}>
      <div className={styles.meta}>
        <span className={styles.metaCount}>{totalArticles}</span>
        <span className={styles.metaLabel}>articles clustered</span>
      </div>

      <nav className={styles.nav} aria-label="Topic clusters">
        <button
          className={`${styles.clusterBtn} ${activeCluster === null ? styles.active : ''}`}
          onClick={() => onSelect(null)}
        >
          <span className={styles.dot} style={{ background: 'var(--text-muted)' }} />
          <span className={styles.label}>All Topics</span>
          <span className={styles.count}>{totalArticles}</span>
        </button>

        {clusters.map((cluster, i) => {
          const color = `var(${CLUSTER_COLORS[i % CLUSTER_COLORS.length]})`;
          const isActive = activeCluster === cluster.id;
          return (
            <button
              key={cluster.id}
              className={`${styles.clusterBtn} ${isActive ? styles.active : ''}`}
              onClick={() => onSelect(cluster.id)}
              style={isActive ? { borderColor: color } : {}}
            >
              <span className={styles.dot} style={{ background: color }} />
              <div className={styles.clusterInfo}>
                <span className={styles.label}>{cluster.label}</span>
                <div className={styles.keywords}>
                  {cluster.keywords.slice(0, 3).join(', ')}
                </div>
              </div>
              <span className={styles.count}>{cluster.articles.length}</span>
            </button>
          );
        })}
      </nav>

      <div className={styles.mlNote}>
        <div className={styles.mlIcon}>🧠</div>
        <p className={styles.mlText}>
          Topics discovered automatically using <strong>TF-IDF + K-Means</strong> clustering on article text.
        </p>
      </div>
    </aside>
  );
};

export default Sidebar;