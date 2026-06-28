import React, { useState } from 'react';
import styles from './ArticleCard.module.css';

const formatDate = (dateStr) => {
  if (!dateStr) return '';
  try {
    const date = new Date(dateStr);
    const now = new Date();
    const diff = Math.floor((now - date) / 1000 / 60);
    if (diff < 60) return `${diff}m ago`;
    if (diff < 1440) return `${Math.floor(diff / 60)}h ago`;
    return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
  } catch {
    return '';
  }
};

const ArticleCard = ({ article, clusterColor, clusterLabel, featured = false }) => {
  const [imgError, setImgError] = useState(false);
  const hasImage = article.image && !imgError;

  return (
    <a
      href={article.url}
      target="_blank"
      rel="noopener noreferrer"
      className={`${styles.card} ${featured ? styles.featured : ''}`}
      aria-label={`Read: ${article.title}`}
    >
      {hasImage && (
        <div className={styles.imageWrap}>
          <img
            src={article.image}
            alt=""
            className={styles.image}
            onError={() => setImgError(true)}
            loading="lazy"
          />
        </div>
      )}

      <div className={styles.body}>
        <div className={styles.meta}>
          <span
            className={styles.clusterTag}
            style={{ color: clusterColor, borderColor: `${clusterColor}44` }}
          >
            {clusterLabel}
          </span>
          <span className={styles.source}>{article.source}</span>
          <span className={styles.time}>{formatDate(article.publishedAt)}</span>
        </div>

        <h3 className={styles.title}>{article.title}</h3>

        {article.description && (
          <p className={styles.description}>{article.description}</p>
        )}

        <div className={styles.footer}>
          <span className={styles.readMore}>Read article →</span>
        </div>
      </div>
    </a>
  );
};

export default ArticleCard;