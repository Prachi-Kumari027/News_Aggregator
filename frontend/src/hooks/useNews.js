import { useState, useCallback } from 'react';
import { fetchClustered } from '../utils/api';

export const useNews = () => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const load = useCallback(async (query = '', n_clusters = 5) => {
    setLoading(true);
    setError(null);
    try {
      const result = await fetchClustered(query, n_clusters);
      setData(result);
    } catch (err) {
      setError(
        err.response?.data?.error ||
        'Could not connect to the server. Make sure the backend is running on port 5000.'
      );
    } finally {
      setLoading(false);
    }
  }, []);

  return { data, loading, error, load };
};