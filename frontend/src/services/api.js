import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

// Create axios instance
const api = axios.create({
  baseURL: API,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests if available
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle response errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired or invalid
      localStorage.removeItem('token');
      window.location.href = '/';
    }
    return Promise.reject(error);
  }
);

// Auth API
export const authAPI = {
  signup: (data) => api.post('/auth/signup', data),
  login: (data) => api.post('/auth/login', data),
  socialLogin: (data) => api.post('/auth/social', data),
  me: () => api.get('/auth/me'),
  logout: () => api.post('/auth/logout'),
};

// Apps API
export const appsAPI = {
  getAll: () => api.get('/apps/'),
  create: (data) => api.post('/apps/', data),
  get: (id) => api.get(`/apps/${id}`),
  update: (id, data) => api.put(`/apps/${id}`, data),
  delete: (id) => api.delete(`/apps/${id}`),
  getFeatured: () => api.get('/apps/showcase/featured'),
};

// Public API (no auth required)
export const publicAPI = {
  getShowcase: () => axios.get(`${API}/apps/showcase/featured`),
  getHealth: () => axios.get(`${API}/health`),
};

export default api;