import axios from 'axios';

const BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000';

const api = axios.create({
  baseURL: BASE_URL,
  timeout: 20000,
});

export const fetchClustered = async (query = '', n_clusters = 5) => {
  const endpoint = query ? '/api/search' : '/api/news';
  const params = { n_clusters };
  if (query) params.q = query;
  const res = await api.get(endpoint, { params });
  return res.data;
};

export const checkHealth = async () => {
  const res = await api.get('/api/health');
  return res.data;
};