import json
import csv
import os
from typing import List, Dict, Any, Optional, Union
import numpy as np

class DatasetLoader:
    """Utility class for loading and managing datasets"""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
    
    def load_tsp_dataset(self, filename: str) -> Dict[str, Any]:
        """Load TSP dataset from file"""
        filepath = os.path.join(self.data_dir, "tsp", filename)
        
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"TSP dataset not found: {filepath}")
        
        if filename.endswith('.json'):
            return self._load_tsp_json(filepath)
        elif filename.endswith('.csv'):
            return self._load_tsp_csv(filepath)
        else:
            raise ValueError("Unsupported file format. Use .json or .csv")
    
    def _load_tsp_json(self, filepath: str) -> Dict[str, Any]:
        """Load TSP data from JSON file"""
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        return {
            'cities': data.get('cities', []),
            'coordinates': data.get('coordinates', []),
            'distance_matrix': data.get('distance_matrix', []),
            'name': data.get('name', 'Unknown'),
            'optimal_cost': data.get('optimal_cost', None)
        }
    
    def _load_tsp_csv(self, filepath: str) -> Dict[str, Any]:
        """Load TSP data from CSV file"""
        cities = []
        coordinates = []
        
        with open(filepath, 'r') as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) >= 3:
                    cities.append(row[0])
                    coordinates.append([float(row[1]), float(row[2])])
        
        # Calculate distance matrix
        distance_matrix = self._calculate_distance_matrix(coordinates)
        
        return {
            'cities': cities,
            'coordinates': coordinates,
            'distance_matrix': distance_matrix,
            'name': os.path.basename(filepath),
            'optimal_cost': None
        }
    
    def load_knapsack_dataset(self, filename: str) -> Dict[str, Any]:
        """Load Knapsack dataset from file"""
        filepath = os.path.join(self.data_dir, "knapsack", filename)
        
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Knapsack dataset not found: {filepath}")
        
        if filename.endswith('.json'):
            return self._load_knapsack_json(filepath)
        elif filename.endswith('.csv'):
            return self._load_knapsack_csv(filepath)
        else:
            raise ValueError("Unsupported file format. Use .json or .csv")
    
    def _load_knapsack_json(self, filepath: str) -> Dict[str, Any]:
        """Load Knapsack data from JSON file"""
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        return {
            'items': data.get('items', []),
            'values': data.get('values', []),
            'weights': data.get('weights', []),
            'capacity': data.get('capacity', 0),
            'name': data.get('name', 'Unknown'),
            'optimal_value': data.get('optimal_value', None)
        }
    
    def _load_knapsack_csv(self, filepath: str) -> Dict[str, Any]:
        """Load Knapsack data from CSV file"""
        items = []
        values = []
        weights = []
        capacity = 0
        
        with open(filepath, 'r') as f:
            reader = csv.reader(f)
            header = next(reader)  # Skip header
            
            for row in reader:
                if len(row) >= 3:
                    items.append(row[0])
                    values.append(float(row[1]))
                    weights.append(float(row[2]))
                elif len(row) == 1:  # Capacity row
                    capacity = float(row[0])
        
        return {
            'items': items,
            'values': values,
            'weights': weights,
            'capacity': capacity,
            'name': os.path.basename(filepath),
            'optimal_value': None
        }
    
    def load_matching_dataset(self, filename: str) -> Dict[str, Any]:
        """Load Matching dataset from file"""
        filepath = os.path.join(self.data_dir, "matching", filename)
        
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Matching dataset not found: {filepath}")
        
        if filename.endswith('.json'):
            return self._load_matching_json(filepath)
        elif filename.endswith('.csv'):
            return self._load_matching_csv(filepath)
        else:
            raise ValueError("Unsupported file format. Use .json or .csv")
    
    def _load_matching_json(self, filepath: str) -> Dict[str, Any]:
        """Load Matching data from JSON file"""
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        return {
            'graph': data.get('graph', []),
            'weights': data.get('weights', []),
            'num_vertices': data.get('num_vertices', 0),
            'name': data.get('name', 'Unknown'),
            'optimal_weight': data.get('optimal_weight', None)
        }
    
    def _load_matching_csv(self, filepath: str) -> Dict[str, Any]:
        """Load Matching data from CSV file"""
        weights = []
        
        with open(filepath, 'r') as f:
            reader = csv.reader(f)
            for row in reader:
                weights.append([float(x) for x in row])
        
        num_vertices = len(weights)
        
        return {
            'graph': self._weights_to_graph(weights),
            'weights': weights,
            'num_vertices': num_vertices,
            'name': os.path.basename(filepath),
            'optimal_weight': None
        }
    
    def _calculate_distance_matrix(self, coordinates: List[List[float]]) -> List[List[float]]:
        """Calculate Euclidean distance matrix from coordinates"""
        n = len(coordinates)
        distance_matrix = [[0.0 for _ in range(n)] for _ in range(n)]
        
        for i in range(n):
            for j in range(n):
                if i != j:
                    dx = coordinates[i][0] - coordinates[j][0]
                    dy = coordinates[i][1] - coordinates[j][1]
                    distance_matrix[i][j] = np.sqrt(dx*dx + dy*dy)
        
        return distance_matrix
    
    def _weights_to_graph(self, weights: List[List[float]]) -> List[List[int]]:
        """Convert weight matrix to adjacency list"""
        n = len(weights)
        graph = [[] for _ in range(n)]
        
        for i in range(n):
            for j in range(n):
                if weights[i][j] > 0:
                    graph[i].append(j)
        
        return graph
    
    def save_results(self, results: Dict[str, Any], filename: str) -> str:
        """Save results to file"""
        results_dir = "results"
        os.makedirs(results_dir, exist_ok=True)
        
        filepath = os.path.join(results_dir, filename)
        
        with open(filepath, 'w') as f:
            json.dump(results, f, indent=2)
        
        return filepath
    
    def list_datasets(self, problem_type: str) -> List[str]:
        """List available datasets for a problem type"""
        problem_dir = os.path.join(self.data_dir, problem_type)
        
        if not os.path.exists(problem_dir):
            return []
        
        files = []
        for filename in os.listdir(problem_dir):
            if filename.endswith(('.json', '.csv')):
                files.append(filename)
        
        return sorted(files)
    
    def create_sample_tsp_dataset(self, num_cities: int = 10, filename: str = "sample_tsp.json") -> str:
        """Create a sample TSP dataset"""
        np.random.seed(42)  # For reproducible results
        
        cities = [f"City_{i}" for i in range(num_cities)]
        coordinates = np.random.uniform(0, 100, (num_cities, 2)).tolist()
        distance_matrix = self._calculate_distance_matrix(coordinates)
        
        dataset = {
            'cities': cities,
            'coordinates': coordinates,
            'distance_matrix': distance_matrix,
            'name': f'Sample TSP ({num_cities} cities)',
            'optimal_cost': None
        }
        
        filepath = os.path.join(self.data_dir, "tsp", filename)
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        
        with open(filepath, 'w') as f:
            json.dump(dataset, f, indent=2)
        
        return filepath
    
    def create_sample_knapsack_dataset(self, num_items: int = 10, filename: str = "sample_knapsack.json") -> str:
        """Create a sample Knapsack dataset"""
        np.random.seed(42)
        
        items = [f"Item_{i}" for i in range(num_items)]
        values = np.random.uniform(10, 100, num_items).tolist()
        weights = np.random.uniform(1, 20, num_items).tolist()
        capacity = sum(weights) * 0.6  # 60% of total weight
        
        dataset = {
            'items': items,
            'values': values,
            'weights': weights,
            'capacity': capacity,
            'name': f'Sample Knapsack ({num_items} items)',
            'optimal_value': None
        }
        
        filepath = os.path.join(self.data_dir, "knapsack", filename)
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        
        with open(filepath, 'w') as f:
            json.dump(dataset, f, indent=2)
        
        return filepath
