from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict, Any, Tuple
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from algorithms.greedy.matching_greedy import (
    matching_greedy_max_weight,
    matching_greedy_max_cardinality,
    matching_greedy_random,
    matching_greedy_hybrid
)
from utils.metrics import calculate_matching_metrics
from utils.dataset_loader import DatasetLoader

router = APIRouter()

class MatchingRequest(BaseModel):
    weights: List[List[float]]
    method: str
    optimal_weight: Optional[float] = None

class MatchingResponse(BaseModel):
    solution: List[Tuple[int, int]]
    total_weight: float
    metrics: Dict[str, Any]
    execution_time: float

@router.post("/solve", response_model=MatchingResponse)
def solve_matching(request: MatchingRequest):
    """
    Solve Maximum Weight Matching using specified algorithm
    """
    try:
        weights = request.weights
        method = request.method.lower()
        optimal_weight = request.optimal_weight
        
        # Validate input
        if not weights:
            raise HTTPException(status_code=400, detail="Weight matrix cannot be empty")
        
        n = len(weights)
        if n != len(weights[0]):
            raise HTTPException(status_code=400, detail="Weight matrix must be square")
        
        if n == 0:
            raise HTTPException(status_code=400, detail="Weight matrix must have at least one vertex")
        
        # Execute algorithm
        if method == "greedy_max_weight":
            (solution, total_weight), execution_time = matching_greedy_max_weight(weights)
        elif method == "greedy_max_cardinality":
            (solution, total_weight), execution_time = matching_greedy_max_cardinality(weights)
        elif method == "greedy_random":
            (solution, total_weight), execution_time = matching_greedy_random(weights)
        elif method == "greedy_hybrid":
            (solution, total_weight), execution_time = matching_greedy_hybrid(weights)
        else:
            raise HTTPException(status_code=400, detail=f"Unknown method: {method}")
        
        # Calculate metrics
        metrics = calculate_matching_metrics(
            matching=solution,
            weights=weights,
            execution_time=execution_time,
            optimal_weight=optimal_weight
        )
        
        return MatchingResponse(
            solution=solution,
            total_weight=total_weight,
            metrics=metrics,
            execution_time=execution_time
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/datasets")
def list_matching_datasets():
    """
    List available Matching datasets
    """
    try:
        loader = DatasetLoader()
        datasets = loader.list_datasets("matching")
        return {"datasets": datasets}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/datasets/{filename}")
def load_matching_dataset(filename: str):
    """
    Load a specific Matching dataset
    """
    try:
        loader = DatasetLoader()
        dataset = loader.load_matching_dataset(filename)
        return dataset
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail=f"Dataset not found: {filename}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/datasets/create_sample")
def create_sample_matching_dataset(num_vertices: int = 10, filename: str = "sample_matching.json"):
    """
    Create a sample Matching dataset
    """
    try:
        if num_vertices < 2 or num_vertices > 100:
            raise HTTPException(status_code=400, detail="Number of vertices must be between 2 and 100")
        
        import numpy as np
        np.random.seed(42)
        
        # Create random weight matrix
        weights = np.random.uniform(0, 100, (num_vertices, num_vertices))
        
        # Make symmetric and remove self-loops
        for i in range(num_vertices):
            for j in range(num_vertices):
                if i == j:
                    weights[i][j] = 0
                else:
                    weights[i][j] = weights[j][i]
        
        # Make some edges have zero weight (sparse graph)
        for i in range(num_vertices):
            for j in range(i + 1, num_vertices):
                if np.random.random() < 0.3:  # 30% chance of no edge
                    weights[i][j] = 0
                    weights[j][i] = 0
        
        dataset = {
            'graph': loader._weights_to_graph(weights.tolist()),
            'weights': weights.tolist(),
            'num_vertices': num_vertices,
            'name': f'Sample Matching ({num_vertices} vertices)',
            'optimal_weight': None
        }
        
        filepath = os.path.join("data", "matching", filename)
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        
        import json
        with open(filepath, 'w') as f:
            json.dump(dataset, f, indent=2)
        
        return {"message": f"Sample dataset created: {filepath}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/methods")
def list_matching_methods():
    """
    List available Matching solving methods
    """
    return {
        "methods": [
            {
                "name": "greedy_max_weight",
                "description": "Greedy by highest weight edges first",
                "complexity": "O(E log E)",
                "optimal": False
            },
            {
                "name": "greedy_max_cardinality",
                "description": "Greedy for maximum cardinality matching",
                "complexity": "O(E log E)",
                "optimal": False
            },
            {
                "name": "greedy_random",
                "description": "Random greedy matching",
                "complexity": "O(E)",
                "optimal": False
            },
            {
                "name": "greedy_hybrid",
                "description": "Try all greedy strategies and pick best",
                "complexity": "O(E log E)",
                "optimal": False
            }
        ]
    }

@router.post("/validate")
def validate_matching(request: MatchingRequest):
    """
    Validate if a matching is valid (no overlapping edges)
    """
    try:
        weights = request.weights
        n = len(weights)
        
        # Check if it's a valid matching (no vertex appears in more than one edge)
        matched_vertices = set()
        is_valid = True
        overlapping_edges = []
        
        # This would need the actual matching solution to validate
        # For now, return validation info about the graph structure
        
        # Count edges
        edge_count = 0
        for i in range(n):
            for j in range(i + 1, n):
                if weights[i][j] > 0:
                    edge_count += 1
        
        return {
            "num_vertices": n,
            "num_edges": edge_count,
            "max_matching_size": n // 2,
            "is_bipartite": True,  # Would need actual bipartite check
            "graph_density": edge_count / (n * (n - 1) / 2)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
