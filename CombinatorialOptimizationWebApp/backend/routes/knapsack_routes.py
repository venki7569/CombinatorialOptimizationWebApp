from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from algorithms.greedy.knapsack_greedy import (
    knapsack_greedy_by_value, 
    knapsack_greedy_by_density, 
    knapsack_greedy_by_weight,
    knapsack_greedy_hybrid
)
from algorithms.dp.knapsack_dp import (
    knapsack_dp, 
    knapsack_dp_optimized, 
    knapsack_dp_fractional,
    knapsack_dp_multiple_capacity
)
from utils.metrics import calculate_knapsack_metrics
from utils.dataset_loader import DatasetLoader

router = APIRouter()

class KnapsackRequest(BaseModel):
    values: List[float]
    weights: List[float]
    capacity: float
    method: str
    optimal_value: Optional[float] = None

class KnapsackResponse(BaseModel):
    solution: List[int]
    total_value: float
    total_weight: float
    metrics: Dict[str, Any]
    execution_time: float

@router.post("/solve", response_model=KnapsackResponse)
def solve_knapsack(request: KnapsackRequest):
    """
    Solve Knapsack problem using specified algorithm
    """
    try:
        values = request.values
        weights = request.weights
        capacity = request.capacity
        method = request.method.lower()
        optimal_value = request.optimal_value
        
        # Validate input
        if not values or not weights:
            raise HTTPException(status_code=400, detail="Values and weights cannot be empty")
        
        if len(values) != len(weights):
            raise HTTPException(status_code=400, detail="Values and weights must have same length")
        
        if capacity <= 0:
            raise HTTPException(status_code=400, detail="Capacity must be positive")
        
        if any(w <= 0 for w in weights):
            raise HTTPException(status_code=400, detail="All weights must be positive")
        
        # Execute algorithm
        if method == "greedy_value":
            (solution, total_value, total_weight), execution_time = knapsack_greedy_by_value(values, weights, capacity)
        elif method == "greedy_density":
            (solution, total_value, total_weight), execution_time = knapsack_greedy_by_density(values, weights, capacity)
        elif method == "greedy_weight":
            (solution, total_value, total_weight), execution_time = knapsack_greedy_by_weight(values, weights, capacity)
        elif method == "greedy_hybrid":
            (solution, total_value, total_weight), execution_time = knapsack_greedy_hybrid(values, weights, capacity)
        elif method == "dp":
            (solution, total_value, total_weight), execution_time = knapsack_dp(values, weights, capacity)
        elif method == "dp_optimized":
            (solution, total_value, total_weight), execution_time = knapsack_dp_optimized(values, weights, capacity)
        elif method == "dp_fractional":
            (solution_fractional, total_value, total_weight), execution_time = knapsack_dp_fractional(values, weights, capacity)
            # Convert fractional solution to integer indices for consistency
            solution = [item[0] for item in solution_fractional if item[1] == 1.0]
        else:
            raise HTTPException(status_code=400, detail=f"Unknown method: {method}")
        
        # Calculate metrics
        metrics = calculate_knapsack_metrics(
            selected_items=solution,
            values=values,
            weights=weights,
            capacity=capacity,
            execution_time=execution_time,
            optimal_value=optimal_value
        )
        
        return KnapsackResponse(
            solution=solution,
            total_value=total_value,
            total_weight=total_weight,
            metrics=metrics,
            execution_time=execution_time
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/datasets")
def list_knapsack_datasets():
    """
    List available Knapsack datasets
    """
    try:
        loader = DatasetLoader()
        datasets = loader.list_datasets("knapsack")
        return {"datasets": datasets}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/datasets/{filename}")
def load_knapsack_dataset(filename: str):
    """
    Load a specific Knapsack dataset
    """
    try:
        loader = DatasetLoader()
        dataset = loader.load_knapsack_dataset(filename)
        return dataset
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail=f"Dataset not found: {filename}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/datasets/create_sample")
def create_sample_knapsack_dataset(num_items: int = 10, filename: str = "sample_knapsack.json"):
    """
    Create a sample Knapsack dataset
    """
    try:
        if num_items < 1 or num_items > 1000:
            raise HTTPException(status_code=400, detail="Number of items must be between 1 and 1000")
        
        loader = DatasetLoader()
        filepath = loader.create_sample_knapsack_dataset(num_items, filename)
        return {"message": f"Sample dataset created: {filepath}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/methods")
def list_knapsack_methods():
    """
    List available Knapsack solving methods
    """
    return {
        "methods": [
            {
                "name": "greedy_value",
                "description": "Greedy by highest value first",
                "complexity": "O(n log n)",
                "optimal": False
            },
            {
                "name": "greedy_density",
                "description": "Greedy by value density (value/weight ratio)",
                "complexity": "O(n log n)",
                "optimal": False
            },
            {
                "name": "greedy_weight",
                "description": "Greedy by lowest weight first",
                "complexity": "O(n log n)",
                "optimal": False
            },
            {
                "name": "greedy_hybrid",
                "description": "Try all greedy strategies and pick best",
                "complexity": "O(n log n)",
                "optimal": False
            },
            {
                "name": "dp",
                "description": "Dynamic programming (exact for 0/1 knapsack)",
                "complexity": "O(nW)",
                "optimal": True
            },
            {
                "name": "dp_optimized",
                "description": "Space-optimized dynamic programming",
                "complexity": "O(nW)",
                "optimal": True
            },
            {
                "name": "dp_fractional",
                "description": "Fractional knapsack (greedy, optimal for fractional)",
                "complexity": "O(n log n)",
                "optimal": True
            }
        ]
    }

@router.post("/solve_multiple")
def solve_multiple_knapsacks(request: KnapsackRequest, capacities: List[float]):
    """
    Solve multiple knapsack problems with different capacities
    """
    try:
        values = request.values
        weights = request.weights
        method = request.method.lower()
        
        # Validate input
        if not values or not weights:
            raise HTTPException(status_code=400, detail="Values and weights cannot be empty")
        
        if len(values) != len(weights):
            raise HTTPException(status_code=400, detail="Values and weights must have same length")
        
        if not capacities:
            raise HTTPException(status_code=400, detail="Capacities list cannot be empty")
        
        if any(c <= 0 for c in capacities):
            raise HTTPException(status_code=400, detail="All capacities must be positive")
        
        # Execute algorithm
        if method == "dp":
            (solutions, total_values, total_weights), execution_time = knapsack_dp_multiple_capacity(values, weights, capacities)
        else:
            raise HTTPException(status_code=400, detail="Only DP method supported for multiple capacities")
        
        # Calculate metrics for each solution
        results = []
        for i, (solution, total_value, total_weight) in enumerate(zip(solutions, total_values, total_weights)):
            metrics = calculate_knapsack_metrics(
                selected_items=solution,
                values=values,
                weights=weights,
                capacity=capacities[i],
                execution_time=execution_time / len(capacities),  # Average time per solution
                optimal_value=request.optimal_value
            )
            
            results.append({
                "capacity": capacities[i],
                "solution": solution,
                "total_value": total_value,
                "total_weight": total_weight,
                "metrics": metrics
            })
        
        return {
            "results": results,
            "total_execution_time": execution_time
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
