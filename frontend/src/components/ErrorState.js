import React from 'react';
import styles from './ErrorState.module.css';

const ErrorState = ({ message, onRetry }) => (
  <div className={styles.wrap} role="alert">
    <div className={styles.icon}>⚠</div>
    <h3 className={styles.title}>Something went wrong</h3>
    <p className={styles.message}>{message}</p>
    <div className={styles.tips}>
      <p>Common fixes:</p>
      <ul>
        <li>Make sure <code>python app.py</code> is running on port 5000</li>
        <li>Check that your <code>.env</code> file has a valid <code>NEWS_API_KEY</code></li>
        <li>The app works without an API key too — it uses mock data</li>
      </ul>
    </div>
    <button className={styles.retryBtn} onClick={onRetry}>
      Try again
    </button>
  </div>
);

export default ErrorState;