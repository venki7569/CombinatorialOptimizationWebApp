import numpy as np
from typing import List, Dict, Any, Optional

def calculate_metrics(
    cost: float,
    solution: List[Any],
    optimal_cost: Optional[float] = None,
    execution_time: float = 0.0,
    memory_usage: Optional[float] = None
) -> Dict[str, Any]:
    """
    Calculate various metrics for algorithm performance
    
    Args:
        cost: The cost of the solution found
        solution: The solution path/items
        optimal_cost: The optimal cost (if known)
        execution_time: Time taken to find solution
        memory_usage: Memory usage (if available)
    
    Returns:
        Dictionary containing various metrics
    """
    metrics = {
        'cost': cost,
        'solution_length': len(solution),
        'execution_time': execution_time,
        'memory_usage': memory_usage
    }
    
    # Calculate optimality gap if optimal cost is known
    if optimal_cost is not None and optimal_cost > 0:
        optimality_gap = (cost - optimal_cost) / optimal_cost
        metrics['optimality_gap'] = optimality_gap
        metrics['optimal_cost'] = optimal_cost
        metrics['is_optimal'] = abs(optimality_gap) < 1e-6
    
    # Calculate solution quality metrics
    if isinstance(solution, list) and len(solution) > 0:
        metrics['solution_complexity'] = len(solution)
        
        # For TSP solutions (circular paths)
        if isinstance(solution[0], (int, float)):
            metrics['path_length'] = len(solution)
    
    return metrics

def calculate_tsp_metrics(
    path: List[int],
    distance_matrix: List[List[float]],
    execution_time: float = 0.0,
    optimal_cost: Optional[float] = None
) -> Dict[str, Any]:
    """Calculate specific metrics for TSP solutions"""
    if not path or not distance_matrix:
        return {'error': 'Invalid input'}
    
    # Calculate total distance
    total_distance = 0
    for i in range(len(path) - 1):
        total_distance += distance_matrix[path[i]][path[i + 1]]
    
    # Add return to start
    total_distance += distance_matrix[path[-1]][path[0]]
    
    metrics = calculate_metrics(
        cost=total_distance,
        solution=path,
        optimal_cost=optimal_cost,
        execution_time=execution_time
    )
    
    metrics['total_distance'] = total_distance
    metrics['num_cities'] = len(path)
    
    return metrics

def calculate_knapsack_metrics(
    selected_items: List[int],
    values: List[float],
    weights: List[float],
    capacity: float,
    execution_time: float = 0.0,
    optimal_value: Optional[float] = None
) -> Dict[str, Any]:
    """Calculate specific metrics for Knapsack solutions"""
    if not selected_items or not values or not weights:
        return {'error': 'Invalid input'}
    
    total_value = sum(values[i] for i in selected_items)
    total_weight = sum(weights[i] for i in selected_items)
    
    metrics = calculate_metrics(
        cost=-total_value,  # Negative because we want to maximize value
        solution=selected_items,
        optimal_cost=-optimal_value if optimal_value else None,
        execution_time=execution_time
    )
    
    metrics['total_value'] = total_value
    metrics['total_weight'] = total_weight
    metrics['capacity_utilization'] = total_weight / capacity if capacity > 0 else 0
    metrics['num_items_selected'] = len(selected_items)
    metrics['is_feasible'] = total_weight <= capacity
    
    return metrics

def calculate_matching_metrics(
    matching: List[tuple],
    weights: List[List[float]],
    execution_time: float = 0.0,
    optimal_weight: Optional[float] = None
) -> Dict[str, Any]:
    """Calculate specific metrics for Matching solutions"""
    if not matching or not weights:
        return {'error': 'Invalid input'}
    
    total_weight = sum(weights[i][j] for i, j in matching)
    
    metrics = calculate_metrics(
        cost=total_weight,
        solution=matching,
        optimal_cost=optimal_weight,
        execution_time=execution_time
    )
    
    metrics['total_weight'] = total_weight
    metrics['num_matches'] = len(matching)
    metrics['matching_size'] = len(matching)
    
    return metrics

def compare_solutions(solutions: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Compare multiple solutions and return comparison metrics"""
    if not solutions:
        return {'error': 'No solutions to compare'}
    
    costs = [sol.get('cost', float('inf')) for sol in solutions]
    times = [sol.get('execution_time', 0) for sol in solutions]
    
    comparison = {
        'num_solutions': len(solutions),
        'best_cost': min(costs),
        'worst_cost': max(costs),
        'average_cost': np.mean(costs),
        'cost_std': np.std(costs),
        'fastest_time': min(times),
        'slowest_time': max(times),
        'average_time': np.mean(times),
        'time_std': np.std(times)
    }
    
    # Find best solution
    best_idx = costs.index(min(costs))
    comparison['best_solution'] = solutions[best_idx]
    
    return comparison
