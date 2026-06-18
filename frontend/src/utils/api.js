import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

// Create axios instance with default config
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests if it exists
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Handle response errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired or invalid
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Auth API
export const authAPI = {
  register: (data) => api.post('/api/users/register', data),
  login: (data) => api.post('/api/users/login', data),
  getProfile: () => api.get('/api/users/me'),
};

// Quiz API
export const quizAPI = {
  getDailyQuiz: () => api.post('/api/quiz/daily'),
  getQuizByCategory: (data) => api.post('/api/quiz/by-category', data),
  submitAnswer: (data) => api.post('/api/quiz/submit', data),
  getQuizHistory: () => api.get('/api/quiz/history'),
};

// Leaderboard API
export const leaderboardAPI = {
  getGlobal: () => api.get('/api/leaderboard/global'),
  getTeam: (teamName) => api.get(`/api/leaderboard/team/${teamName}`),
};

// User API
export const userAPI = {
  getStats: () => api.get('/api/users/stats'),
  getBadges: () => api.get('/api/users/badges'),
};

export default api;

// Made with Bob
