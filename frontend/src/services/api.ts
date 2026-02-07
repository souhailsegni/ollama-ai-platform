import axios, { AxiosInstance } from 'axios';
import { useAuthStore } from '../store/authStore';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

class ApiService {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: `${API_URL}/api/v1`,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Add auth token to requests
    this.client.interceptors.request.use((config) => {
      const token = useAuthStore.getState().token;
      if (token) {
        config.headers.Authorization = `Bearer ${token}`;
      }
      return config;
    });

    // Handle auth errors
    this.client.interceptors.response.use(
      (response) => response,
      (error) => {
        if (error.response?.status === 401) {
          useAuthStore.getState().clearAuth();
          window.location.href = '/login';
        }
        return Promise.reject(error);
      }
    );
  }

  // Auth endpoints
  async register(email: string, username: string, password: string) {
    const response = await this.client.post('/users/register', {
      email,
      username,
      password,
    });
    return response.data;
  }

  async login(email: string, password: string) {
    const response = await this.client.post('/users/login', {
      email,
      password,
    });
    return response.data;
  }

  async getCurrentUser() {
    const response = await this.client.get('/users/me');
    return response.data;
  }

  // Chat endpoints
  async sendMessage(model: string, messages: any[], temperature: number = 0.7) {
    const response = await this.client.post('/chat/', {
      model,
      messages,
      temperature,
      stream: false,
    });
    return response.data;
  }

  async getConversations(skip: number = 0, limit: number = 50) {
    const response = await this.client.get('/chat/conversations', {
      params: { skip, limit },
    });
    return response.data;
  }

  async getConversation(conversationId: number) {
    const response = await this.client.get(`/chat/conversations/${conversationId}`);
    return response.data;
  }

  async deleteConversation(conversationId: number) {
    const response = await this.client.delete(`/chat/conversations/${conversationId}`);
    return response.data;
  }

  // Models endpoints
  async listModels() {
    const response = await this.client.get('/models/');
    return response.data;
  }

  async pullModel(modelName: string) {
    const response = await this.client.post('/models/pull', {
      name: modelName,
    });
    return response.data;
  }

  async deleteModel(modelName: string) {
    const response = await this.client.delete(`/models/${modelName}`);
    return response.data;
  }

  // Health endpoint
  async healthCheck() {
    const response = await this.client.get('/health/');
    return response.data;
  }
}

export const apiService = new ApiService();
