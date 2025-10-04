import axios from 'axios';

const API_BASE = process.env.REACT_APP_API_URL || 'http://localhost:8000';

// Create axios instance with default config
const apiClient = axios.create({
  baseURL: API_BASE,
  timeout: 30000, // 30 seconds timeout
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor
apiClient.interceptors.request.use(
  (config) => {
    console.log(`Making ${config.method?.toUpperCase()} request to ${config.url}`);
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor
apiClient.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    console.error('API Error:', error.response?.data || error.message);
    return Promise.reject(error);
  }
);

const api = {
  // Health check
  async healthCheck() {
    const response = await apiClient.get('/health');
    return response.data;
  },

  // Get available datasets for a problem type
  async getDatasets(problemType) {
    const response = await apiClient.get(`/${problemType}/datasets`);
    return response.data;
  },

  // Load a specific dataset
  async loadDataset(problemType, filename) {
    const response = await apiClient.get(`/${problemType}/datasets/${filename}`);
    return response.data;
  },

  // Create sample dataset
  async createSampleDataset(problemType, params = {}) {
    const response = await apiClient.post(`/${problemType}/datasets/create_sample`, null, {
      params: params
    });
    return response.data;
  },

  // Get available methods for a problem type
  async getMethods(problemType) {
    const response = await apiClient.get(`/${problemType}/methods`);
    return response.data;
  },

  // Solve TSP problem
  async solveTSP(distanceMatrix, method, startCity = 0, optimalCost = null) {
    const response = await apiClient.post('/tsp/solve', {
      distance_matrix: distanceMatrix,
      method: method,
      start_city: startCity,
      optimal_cost: optimalCost
    });
    return response.data;
  },

  // Solve Knapsack problem
  async solveKnapsack(values, weights, capacity, method, optimalValue = null) {
    const response = await apiClient.post('/knapsack/solve', {
      values: values,
      weights: weights,
      capacity: capacity,
      method: method,
      optimal_value: optimalValue
    });
    return response.data;
  },

  // Solve Matching problem
  async solveMatching(weights, method, optimalWeight = null) {
    const response = await apiClient.post('/matching/solve', {
      weights: weights,
      method: method,
      optimal_weight: optimalWeight
    });
    return response.data;
  },

  // Generic solve problem method
  async solveProblem(problemType, method, dataset) {
    switch (problemType) {
      case 'tsp':
        return await this.solveTSP(
          dataset.distance_matrix,
          method,
          dataset.start_city || 0,
          dataset.optimal_cost
        );
      
      case 'knapsack':
        return await this.solveKnapsack(
          dataset.values,
          dataset.weights,
          dataset.capacity,
          method,
          dataset.optimal_value
        );
      
      case 'matching':
        return await this.solveMatching(
          dataset.weights,
          method,
          dataset.optimal_weight
        );
      
      default:
        throw new Error(`Unknown problem type: ${problemType}`);
    }
  },

  // Solve multiple knapsack problems
  async solveMultipleKnapsacks(values, weights, capacities, method) {
    const response = await apiClient.post('/knapsack/solve_multiple', {
      values: values,
      weights: weights,
      capacity: capacities[0], // API expects single capacity in request body
      method: method
    }, {
      params: { capacities: capacities }
    });
    return response.data;
  },

  // Validate matching
  async validateMatching(weights) {
    const response = await apiClient.post('/matching/validate', {
      weights: weights,
      method: 'validation'
    });
    return response.data;
  },

  // Upload custom dataset (if implemented in backend)
  async uploadDataset(problemType, file, filename) {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('filename', filename);

    const response = await apiClient.post(`/${problemType}/datasets/upload`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  },

  // Save results
  async saveResults(problemType, results, filename) {
    const response = await apiClient.post(`/${problemType}/results/save`, {
      results: results,
      filename: filename
    });
    return response.data;
  },

  // Get saved results
  async getSavedResults(problemType, filename) {
    const response = await apiClient.get(`/${problemType}/results/${filename}`);
    return response.data;
  },

  // Compare algorithms
  async compareAlgorithms(problemType, dataset, methods) {
    const promises = methods.map(method => 
      this.solveProblem(problemType, method, dataset)
        .catch(error => ({ error: error.message, method }))
    );
    
    const results = await Promise.all(promises);
    return results;
  },

  // Benchmark performance
  async benchmarkPerformance(problemType, dataset, method, iterations = 5) {
    const results = [];
    
    for (let i = 0; i < iterations; i++) {
      try {
        const result = await this.solveProblem(problemType, method, dataset);
        results.push({
          iteration: i + 1,
          execution_time: result.execution_time,
          cost: result.cost || result.total_value || result.total_weight,
          success: true
        });
      } catch (error) {
        results.push({
          iteration: i + 1,
          error: error.message,
          success: false
        });
      }
    }
    
    return {
      method,
      iterations,
      results,
      average_time: results
        .filter(r => r.success)
        .reduce((sum, r) => sum + r.execution_time, 0) / results.filter(r => r.success).length,
      success_rate: results.filter(r => r.success).length / results.length
    };
  }
};

export default api;
