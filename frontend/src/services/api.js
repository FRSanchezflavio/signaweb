import axios from 'axios';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1';

const api = axios.create({
  baseURL: API_URL,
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

export const authService = {
  login: async (email, password) => {
    const formData = new FormData();
    formData.append('username', email);
    formData.append('password', password);
    
    const response = await api.post('/auth/login', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
    
    if (response.data.access_token) {
      localStorage.setItem('token', response.data.access_token);
    }
    
    return response.data;
  },
  
  register: async (userData) => {
    const response = await api.post('/auth/register', userData);
    return response.data;
  },
  
  logout: () => {
    localStorage.removeItem('token');
  },
};

export const crimeService = {
  processWithAI: async (texto) => {
    const response = await api.post('/crimes/process-ai', { texto });
    return response.data;
  },
  
  createReport: async (reportData) => {
    const response = await api.post('/crimes/', reportData);
    return response.data;
  },
  
  getReports: async (skip = 0, limit = 100) => {
    const response = await api.get(`/crimes/?skip=${skip}&limit=${limit}`);
    return response.data;
  },
  
  getReport: async (id) => {
    const response = await api.get(`/crimes/${id}`);
    return response.data;
  },
};

export default api;
