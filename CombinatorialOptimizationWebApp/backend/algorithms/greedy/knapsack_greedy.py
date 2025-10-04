import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from utils.timer import time_function
from typing import List, Tuple

@time_function
def knapsack_greedy_by_value(values: List[float], weights: List[float], capacity: float) -> Tuple[List[int], float, float]:
    """
    Solve Knapsack using greedy algorithm by value (highest value first)
    
    Args:
        values: List of item values
        weights: List of item weights
        capacity: Knapsack capacity
    
    Returns:
        Tuple of (selected_items, total_value, total_weight)
    """
    n = len(values)
    if n == 0 or capacity <= 0:
        return [], 0.0, 0.0
    
    # Sort items by value (descending)
    items = [(i, values[i], weights[i]) for i in range(n)]
    items.sort(key=lambda x: x[1], reverse=True)
    
    selected_items = []
    total_value = 0.0
    total_weight = 0.0
    
    for item_idx, value, weight in items:
        if total_weight + weight <= capacity:
            selected_items.append(item_idx)
            total_value += value
            total_weight += weight
    
    return selected_items, total_value, total_weight

@time_function
def knapsack_greedy_by_density(values: List[float], weights: List[float], capacity: float) -> Tuple[List[int], float, float]:
    """
    Solve Knapsack using greedy algorithm by value density (value/weight ratio)
    
    Args:
        values: List of item values
        weights: List of item weights
        capacity: Knapsack capacity
    
    Returns:
        Tuple of (selected_items, total_value, total_weight)
    """
    n = len(values)
    if n == 0 or capacity <= 0:
        return [], 0.0, 0.0
    
    # Sort items by value density (descending)
    items = [(i, values[i], weights[i], values[i]/weights[i] if weights[i] > 0 else 0) for i in range(n)]
    items.sort(key=lambda x: x[3], reverse=True)
    
    selected_items = []
    total_value = 0.0
    total_weight = 0.0
    
    for item_idx, value, weight, density in items:
        if total_weight + weight <= capacity:
            selected_items.append(item_idx)
            total_value += value
            total_weight += weight
    
    return selected_items, total_value, total_weight

@time_function
def knapsack_greedy_by_weight(values: List[float], weights: List[float], capacity: float) -> Tuple[List[int], float, float]:
    """
    Solve Knapsack using greedy algorithm by weight (lightest first)
    
    Args:
        values: List of item values
        weights: List of item weights
        capacity: Knapsack capacity
    
    Returns:
        Tuple of (selected_items, total_value, total_weight)
    """
    n = len(values)
    if n == 0 or capacity <= 0:
        return [], 0.0, 0.0
    
    # Sort items by weight (ascending)
    items = [(i, values[i], weights[i]) for i in range(n)]
    items.sort(key=lambda x: x[2])
    
    selected_items = []
    total_value = 0.0
    total_weight = 0.0
    
    for item_idx, value, weight in items:
        if total_weight + weight <= capacity:
            selected_items.append(item_idx)
            total_value += value
            total_weight += weight
    
    return selected_items, total_value, total_weight

@time_function
def knapsack_greedy_hybrid(values: List[float], weights: List[float], capacity: float) -> Tuple[List[int], float, float]:
    """
    Solve Knapsack using hybrid greedy approach (try multiple strategies and pick best)
    
    Args:
        values: List of item values
        weights: List of item weights
        capacity: Knapsack capacity
    
    Returns:
        Tuple of (selected_items, total_value, total_weight)
    """
    # Try all greedy strategies
    strategies = [
        knapsack_greedy_by_value(values, weights, capacity),
        knapsack_greedy_by_density(values, weights, capacity),
        knapsack_greedy_by_weight(values, weights, capacity)
    ]
    
    # Pick the best solution
    best_solution = max(strategies, key=lambda x: x[1])  # Max by total_value
    
    return best_solution
