import React from 'react';
import styles from './LoadingState.module.css';

const LoadingState = () => (
  <div className={styles.wrap} role="status" aria-live="polite">
    <div className={styles.spinner} aria-hidden="true" />
    <p className={styles.primary}>Fetching &amp; clustering articles…</p>
    <p className={styles.secondary}>Running TF-IDF vectorization and K-Means on your news</p>
    <div className={styles.skeletons}>
      {[1, 2, 3, 4, 5, 6].map(i => (
        <div key={i} className={styles.skeleton} style={{ animationDelay: `${i * 0.08}s` }}>
          <div className={styles.skImg} />
          <div className={styles.skLines}>
            <div className={styles.skLine} style={{ width: '60%' }} />
            <div className={styles.skLine} style={{ width: '90%' }} />
            <div className={styles.skLine} style={{ width: '75%' }} />
          </div>
        </div>
      ))}
    </div>
  </div>
);

export default LoadingState;