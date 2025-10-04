import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from utils.timer import time_function
from typing import List, Tuple, Set

@time_function
def matching_greedy_max_weight(weights: List[List[float]]) -> Tuple[List[Tuple[int, int]], float]:
    """
    Solve Maximum Weight Matching using greedy algorithm (highest weight edges first)
    
    Args:
        weights: 2D matrix of edge weights
    
    Returns:
        Tuple of (matching_edges, total_weight)
    """
    n = len(weights)
    if n == 0:
        return [], 0.0
    
    # Create list of all edges with their weights
    edges = []
    for i in range(n):
        for j in range(i + 1, n):  # Only upper triangle to avoid duplicates
            if weights[i][j] > 0:
                edges.append((i, j, weights[i][j]))
    
    # Sort edges by weight (descending)
    edges.sort(key=lambda x: x[2], reverse=True)
    
    # Greedy selection
    matching = []
    matched_vertices = set()
    total_weight = 0.0
    
    for i, j, weight in edges:
        if i not in matched_vertices and j not in matched_vertices:
            matching.append((i, j))
            matched_vertices.add(i)
            matched_vertices.add(j)
            total_weight += weight
    
    return matching, total_weight

@time_function
def matching_greedy_max_cardinality(weights: List[List[float]]) -> Tuple[List[Tuple[int, int]], float]:
    """
    Solve Maximum Cardinality Matching using greedy algorithm (any available edge)
    
    Args:
        weights: 2D matrix of edge weights
    
    Returns:
        Tuple of (matching_edges, total_weight)
    """
    n = len(weights)
    if n == 0:
        return [], 0.0
    
    # Create list of all edges
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            if weights[i][j] > 0:
                edges.append((i, j, weights[i][j]))
    
    # Sort edges by weight (descending) for tie-breaking
    edges.sort(key=lambda x: x[2], reverse=True)
    
    # Greedy selection
    matching = []
    matched_vertices = set()
    total_weight = 0.0
    
    for i, j, weight in edges:
        if i not in matched_vertices and j not in matched_vertices:
            matching.append((i, j))
            matched_vertices.add(i)
            matched_vertices.add(j)
            total_weight += weight
    
    return matching, total_weight

@time_function
def matching_greedy_random(weights: List[List[float]]) -> Tuple[List[Tuple[int, int]], float]:
    """
    Solve Matching using random greedy algorithm
    
    Args:
        weights: 2D matrix of edge weights
    
    Returns:
        Tuple of (matching_edges, total_weight)
    """
    import random
    
    n = len(weights)
    if n == 0:
        return [], 0.0
    
    # Create list of all edges
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            if weights[i][j] > 0:
                edges.append((i, j, weights[i][j]))
    
    # Randomize order
    random.shuffle(edges)
    
    # Greedy selection
    matching = []
    matched_vertices = set()
    total_weight = 0.0
    
    for i, j, weight in edges:
        if i not in matched_vertices and j not in matched_vertices:
            matching.append((i, j))
            matched_vertices.add(i)
            matched_vertices.add(j)
            total_weight += weight
    
    return matching, total_weight

@time_function
def matching_greedy_hybrid(weights: List[List[float]]) -> Tuple[List[Tuple[int, int]], float]:
    """
    Solve Matching using hybrid greedy approach (try multiple strategies and pick best)
    
    Args:
        weights: 2D matrix of edge weights
    
    Returns:
        Tuple of (matching_edges, total_weight)
    """
    # Try multiple greedy strategies
    strategies = [
        matching_greedy_max_weight(weights),
        matching_greedy_max_cardinality(weights),
        matching_greedy_random(weights)
    ]
    
    # Pick the best solution (highest total weight)
    best_solution = max(strategies, key=lambda x: x[1])
    
    return best_solution
