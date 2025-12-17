import axios from 'axios';

const API_BASE_URL = 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const validateNIC = async (nic) => {
  try {
    const response = await api.post('/validate', { nic });
    return response.data;
  } catch (error) {
    throw error.response?.data || { error: 'Network error', message: error.message };
  }
};

export const getDFADefinition = async () => {
  try {
    const response = await api.get('/dfa');
    return response.data;
  } catch (error) {
    throw error.response?.data || { error: 'Network error', message: error.message };
  }
};

export const getVisualizationDiagram = async () => {
  try {
    const response = await api.get('/visualization/diagram');
    return response.data;
  } catch (error) {
    throw error.response?.data || { error: 'Network error', message: error.message };
  }
};

export const getStepByStep = async (nic) => {
  try {
    const response = await api.get(`/visualization/steps/${nic}`);
    return response.data;
  } catch (error) {
    throw error.response?.data || { error: 'Network error', message: error.message };
  }
};

export const getExamples = async () => {
  try {
    const response = await api.get('/examples');
    return response.data;
  } catch (error) {
    throw error.response?.data || { error: 'Network error', message: error.message };
  }
};

export const runTests = async () => {
  try {
    const response = await api.get('/test');
    return response.data;
  } catch (error) {
    throw error.response?.data || { error: 'Network error', message: error.message };
  }
};

export default api;
