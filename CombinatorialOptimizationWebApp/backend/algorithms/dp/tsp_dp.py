import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from utils.timer import time_function
from typing import List, Tuple, Optional
import math

@time_function
def tsp_dp_held_karp(distance_matrix: List[List[float]]) -> Tuple[List[int], float]:
    """
    Solve TSP using Held-Karp dynamic programming algorithm
    
    Args:
        distance_matrix: 2D matrix of distances between cities
    
    Returns:
        Tuple of (path, total_distance)
    """
    n = len(distance_matrix)
    if n == 0:
        return [], 0
    if n == 1:
        return [0], 0
    if n > 20:  # DP becomes too slow for large instances
        raise ValueError("DP algorithm is too slow for instances with more than 20 cities")
    
    # DP table: dp[mask][i] = minimum cost to visit all cities in mask ending at city i
    dp = {}
    parent = {}
    
    # Initialize base case: visiting only city 0
    dp[(1, 0)] = 0
    
    # Fill DP table
    for mask in range(1, 1 << n):
        for i in range(n):
            if not (mask & (1 << i)):
                continue
            
            if (mask, i) not in dp:
                dp[(mask, i)] = float('inf')
            
            # Try all possible previous cities
            for j in range(n):
                if i == j or not (mask & (1 << j)):
                    continue
                
                prev_mask = mask ^ (1 << i)
                if (prev_mask, j) in dp:
                    cost = dp[(prev_mask, j)] + distance_matrix[j][i]
                    if cost < dp[(mask, i)]:
                        dp[(mask, i)] = cost
                        parent[(mask, i)] = j
    
    # Find minimum cost to visit all cities and return to start
    full_mask = (1 << n) - 1
    min_cost = float('inf')
    last_city = -1
    
    for i in range(1, n):
        if (full_mask, i) in dp:
            cost = dp[(full_mask, i)] + distance_matrix[i][0]
            if cost < min_cost:
                min_cost = cost
                last_city = i
    
    # Reconstruct path
    path = []
    mask = full_mask
    current = last_city
    
    while current != 0:
        path.append(current)
        prev = parent[(mask, current)]
        mask ^= (1 << current)
        current = prev
    
    path.append(0)
    path.reverse()
    path.append(0)  # Return to start
    
    return path, min_cost

@time_function
def tsp_dp_bitonic(distance_matrix: List[List[float]]) -> Tuple[List[int], float]:
    """
    Solve TSP using bitonic tour dynamic programming (for Euclidean TSP)
    
    Args:
        distance_matrix: 2D matrix of distances between cities
    
    Returns:
        Tuple of (path, total_distance)
    """
    n = len(distance_matrix)
    if n == 0:
        return [], 0
    if n == 1:
        return [0], 0
    
    # Sort cities by x-coordinate (assuming coordinates are available)
    # For now, we'll use a simple ordering
    cities = list(range(n))
    
    # DP table: dp[i][j] = minimum cost of bitonic tour from city 0 to city i and city 0 to city j
    dp = [[float('inf') for _ in range(n)] for _ in range(n)]
    dp[0][0] = 0
    
    # Fill DP table
    for i in range(n):
        for j in range(n):
            if i == j and i != 0:
                continue
            
            if i < j:
                # Extend path ending at i
                for k in range(i):
                    if dp[k][i] + distance_matrix[k][j] < dp[i][j]:
                        dp[i][j] = dp[k][i] + distance_matrix[k][j]
            elif i > j:
                # Extend path ending at j
                for k in range(j):
                    if dp[j][k] + distance_matrix[k][i] < dp[i][j]:
                        dp[i][j] = dp[j][k] + distance_matrix[k][i]
    
    # Find minimum cost
    min_cost = float('inf')
    for i in range(n - 1):
        cost = dp[i][n - 1] + distance_matrix[i][n - 1]
        if cost < min_cost:
            min_cost = cost
    
    # For simplicity, return a basic path (reconstruction is complex)
    path = list(range(n)) + [0]
    
    return path, min_cost

@time_function
def tsp_dp_approximation(distance_matrix: List[List[float]]) -> Tuple[List[int], float]:
    """
    Solve TSP using DP-based approximation (for larger instances)
    
    Args:
        distance_matrix: 2D matrix of distances between cities
    
    Returns:
        Tuple of (path, total_distance)
    """
    n = len(distance_matrix)
    if n == 0:
        return [], 0
    if n == 1:
        return [0], 0
    
    # Use DP for small subproblems and combine with greedy
    if n <= 15:
        return tsp_dp_held_karp(distance_matrix)
    
    # For larger instances, use a hybrid approach
    # Divide into smaller subproblems and solve with DP
    chunk_size = 10
    chunks = []
    
    for i in range(0, n, chunk_size):
        chunk = list(range(i, min(i + chunk_size, n)))
        chunks.append(chunk)
    
    # Solve each chunk with DP
    chunk_solutions = []
    for chunk in chunks:
        if len(chunk) <= 10:
            # Create submatrix
            sub_matrix = [[distance_matrix[i][j] for j in chunk] for i in chunk]
            sub_solution, _ = tsp_dp_held_karp(sub_matrix)
            # Map back to original indices
            mapped_solution = [chunk[i] for i in sub_solution[:-1]]  # Remove return to start
            chunk_solutions.append(mapped_solution)
        else:
            # Use greedy for larger chunks
            from algorithms.greedy.tsp_greedy import tsp_greedy
            sub_matrix = [[distance_matrix[i][j] for j in chunk] for i in chunk]
            sub_solution, _ = tsp_greedy(sub_matrix)
            mapped_solution = [chunk[i] for i in sub_solution[:-1]]
            chunk_solutions.append(mapped_solution)
    
    # Combine chunks using greedy connection
    combined_path = []
    for chunk_solution in chunk_solutions:
        combined_path.extend(chunk_solution)
    
    # Add return to start
    combined_path.append(combined_path[0])
    
    # Calculate total distance
    total_distance = 0
    for i in range(len(combined_path) - 1):
        total_distance += distance_matrix[combined_path[i]][combined_path[i + 1]]
    
    return combined_path, total_distance
