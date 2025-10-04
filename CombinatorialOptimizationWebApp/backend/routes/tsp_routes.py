from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from algorithms.greedy.tsp_greedy import tsp_greedy, tsp_greedy_2opt, tsp_greedy_closest_insertion
from algorithms.dp.tsp_dp import tsp_dp_held_karp, tsp_dp_approximation
from utils.metrics import calculate_tsp_metrics
from utils.dataset_loader import DatasetLoader

router = APIRouter()

class TSPRequest(BaseModel):
    distance_matrix: List[List[float]]
    method: str
    start_city: Optional[int] = 0
    optimal_cost: Optional[float] = None

class TSPResponse(BaseModel):
    solution: List[int]
    cost: float
    metrics: Dict[str, Any]
    execution_time: float

@router.post("/solve", response_model=TSPResponse)
def solve_tsp(request: TSPRequest):
    """
    Solve TSP using specified algorithm
    """
    try:
        distance_matrix = request.distance_matrix
        method = request.method.lower()
        start_city = request.start_city or 0
        optimal_cost = request.optimal_cost
        
        # Validate input
        if not distance_matrix:
            raise HTTPException(status_code=400, detail="Distance matrix cannot be empty")
        
        n = len(distance_matrix)
        if n != len(distance_matrix[0]):
            raise HTTPException(status_code=400, detail="Distance matrix must be square")
        
        if start_city < 0 or start_city >= n:
            raise HTTPException(status_code=400, detail="Invalid start city")
        
        # Execute algorithm
        if method == "greedy":
            (solution, cost), execution_time = tsp_greedy(distance_matrix, start_city)
        elif method == "greedy_2opt":
            (solution, cost), execution_time = tsp_greedy_2opt(distance_matrix, start_city)
        elif method == "greedy_closest_insertion":
            (solution, cost), execution_time = tsp_greedy_closest_insertion(distance_matrix, start_city)
        elif method == "dp_held_karp":
            (solution, cost), execution_time = tsp_dp_held_karp(distance_matrix)
        elif method == "dp_approximation":
            (solution, cost), execution_time = tsp_dp_approximation(distance_matrix)
        else:
            raise HTTPException(status_code=400, detail=f"Unknown method: {method}")
        
        # Calculate metrics
        metrics = calculate_tsp_metrics(
            path=solution,
            distance_matrix=distance_matrix,
            execution_time=execution_time,
            optimal_cost=optimal_cost
        )
        
        return TSPResponse(
            solution=solution,
            cost=cost,
            metrics=metrics,
            execution_time=execution_time
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/datasets")
def list_tsp_datasets():
    """
    List available TSP datasets
    """
    try:
        loader = DatasetLoader()
        datasets = loader.list_datasets("tsp")
        return {"datasets": datasets}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/datasets/{filename}")
def load_tsp_dataset(filename: str):
    """
    Load a specific TSP dataset
    """
    try:
        loader = DatasetLoader()
        dataset = loader.load_tsp_dataset(filename)
        return dataset
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail=f"Dataset not found: {filename}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/datasets/create_sample")
def create_sample_tsp_dataset(num_cities: int = 10, filename: str = "sample_tsp.json"):
    """
    Create a sample TSP dataset
    """
    try:
        if num_cities < 2 or num_cities > 100:
            raise HTTPException(status_code=400, detail="Number of cities must be between 2 and 100")
        
        loader = DatasetLoader()
        filepath = loader.create_sample_tsp_dataset(num_cities, filename)
        return {"message": f"Sample dataset created: {filepath}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/methods")
def list_tsp_methods():
    """
    List available TSP solving methods
    """
    return {
        "methods": [
            {
                "name": "greedy",
                "description": "Nearest neighbor greedy algorithm",
                "complexity": "O(n²)",
                "optimal": False
            },
            {
                "name": "greedy_2opt",
                "description": "Greedy with 2-opt improvement",
                "complexity": "O(n²)",
                "optimal": False
            },
            {
                "name": "greedy_closest_insertion",
                "description": "Closest insertion heuristic",
                "complexity": "O(n²)",
                "optimal": False
            },
            {
                "name": "dp_held_karp",
                "description": "Held-Karp dynamic programming (exact)",
                "complexity": "O(n²2ⁿ)",
                "optimal": True,
                "note": "Only for instances with ≤20 cities"
            },
            {
                "name": "dp_approximation",
                "description": "DP-based approximation for larger instances",
                "complexity": "O(n²2ⁿ) for small chunks",
                "optimal": False
            }
        ]
    }
