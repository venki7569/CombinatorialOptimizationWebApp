import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from utils.timer import time_function
from typing import List, Tuple

@time_function
def knapsack_dp(values: List[float], weights: List[float], capacity: float) -> Tuple[List[int], float, float]:
    """
    Solve 0/1 Knapsack using dynamic programming
    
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
    
    # Convert capacity to integer if it's not
    capacity_int = int(capacity)
    
    # DP table: dp[i][w] = maximum value using first i items with weight limit w
    dp = [[0 for _ in range(capacity_int + 1)] for _ in range(n + 1)]
    
    # Fill DP table
    for i in range(1, n + 1):
        for w in range(capacity_int + 1):
            # Don't take item i-1
            dp[i][w] = dp[i-1][w]
            
            # Take item i-1 if it fits
            if int(weights[i-1]) <= w:
                take_value = dp[i-1][w - int(weights[i-1])] + values[i-1]
                dp[i][w] = max(dp[i][w], take_value)
    
    # Backtrack to find selected items
    selected_items = []
    w = capacity_int
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            selected_items.append(i-1)
            w -= int(weights[i-1])
    
    selected_items.reverse()
    
    # Calculate totals
    total_value = sum(values[i] for i in selected_items)
    total_weight = sum(weights[i] for i in selected_items)
    
    return selected_items, total_value, total_weight

@time_function
def knapsack_dp_optimized(values: List[float], weights: List[float], capacity: float) -> Tuple[List[int], float, float]:
    """
    Solve 0/1 Knapsack using space-optimized dynamic programming
    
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
    
    capacity_int = int(capacity)
    
    # Use only 1D array for space optimization
    dp = [0 for _ in range(capacity_int + 1)]
    
    # Fill DP table
    for i in range(n):
        # Traverse capacity in reverse to avoid using updated values
        for w in range(capacity_int, int(weights[i]) - 1, -1):
            dp[w] = max(dp[w], dp[w - int(weights[i])] + values[i])
    
    # Backtrack to find selected items (requires storing decisions)
    # For space optimization, we'll use a different approach
    selected_items = []
    w = capacity_int
    
    # Re-run with decision tracking
    dp_with_decisions = [[0 for _ in range(capacity_int + 1)] for _ in range(n + 1)]
    decisions = [[False for _ in range(capacity_int + 1)] for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for w in range(capacity_int + 1):
            dp_with_decisions[i][w] = dp_with_decisions[i-1][w]
            
            if int(weights[i-1]) <= w:
                take_value = dp_with_decisions[i-1][w - int(weights[i-1])] + values[i-1]
                if take_value > dp_with_decisions[i][w]:
                    dp_with_decisions[i][w] = take_value
                    decisions[i][w] = True
    
    # Backtrack
    w = capacity_int
    for i in range(n, 0, -1):
        if decisions[i][w]:
            selected_items.append(i-1)
            w -= int(weights[i-1])
    
    selected_items.reverse()
    
    # Calculate totals
    total_value = sum(values[i] for i in selected_items)
    total_weight = sum(weights[i] for i in selected_items)
    
    return selected_items, total_value, total_weight

@time_function
def knapsack_dp_fractional(values: List[float], weights: List[float], capacity: float) -> Tuple[List[Tuple[int, float]], float, float]:
    """
    Solve Fractional Knapsack using greedy approach (optimal for fractional)
    
    Args:
        values: List of item values
        weights: List of item weights
        capacity: Knapsack capacity
    
    Returns:
        Tuple of (selected_items_with_fractions, total_value, total_weight)
    """
    n = len(values)
    if n == 0 or capacity <= 0:
        return [], 0.0, 0.0
    
    # Sort items by value density
    items = [(i, values[i], weights[i], values[i]/weights[i] if weights[i] > 0 else 0) for i in range(n)]
    items.sort(key=lambda x: x[3], reverse=True)
    
    selected_items = []
    total_value = 0.0
    total_weight = 0.0
    remaining_capacity = capacity
    
    for item_idx, value, weight, density in items:
        if remaining_capacity <= 0:
            break
        
        if weight <= remaining_capacity:
            # Take entire item
            selected_items.append((item_idx, 1.0))
            total_value += value
            total_weight += weight
            remaining_capacity -= weight
        else:
            # Take fraction of item
            fraction = remaining_capacity / weight
            selected_items.append((item_idx, fraction))
            total_value += value * fraction
            total_weight += weight * fraction
            remaining_capacity = 0
    
    return selected_items, total_value, total_weight

@time_function
def knapsack_dp_multiple_capacity(values: List[float], weights: List[float], capacities: List[float]) -> Tuple[List[List[int]], List[float], List[float]]:
    """
    Solve multiple knapsack problems with different capacities
    
    Args:
        values: List of item values
        weights: List of item weights
        capacities: List of knapsack capacities
    
    Returns:
        Tuple of (list_of_selected_items, list_of_total_values, list_of_total_weights)
    """
    results = []
    
    for capacity in capacities:
        selected_items, total_value, total_weight = knapsack_dp(values, weights, capacity)
        results.append((selected_items, total_value, total_weight))
    
    # Unpack results
    selected_items_list = [result[0] for result in results]
    total_values = [result[1] for result in results]
    total_weights = [result[2] for result in results]
    
    return selected_items_list, total_values, total_weights
