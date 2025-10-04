import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from utils.timer import time_function
from typing import List, Tuple

@time_function
def tsp_greedy(distance_matrix: List[List[float]], start_city: int = 0) -> Tuple[List[int], float]:
    """
    Solve TSP using greedy nearest neighbor algorithm
    
    Args:
        distance_matrix: 2D matrix of distances between cities
        start_city: Starting city index
    
    Returns:
        Tuple of (path, total_distance)
    """
    n = len(distance_matrix)
    if n == 0:
        return [], 0
    
    if n == 1:
        return [0], 0
    
    # Initialize
    path = [start_city]
    unvisited = set(range(n)) - {start_city}
    current_city = start_city
    total_distance = 0
    
    # Greedy selection
    while unvisited:
        # Find nearest unvisited city
        nearest_city = min(unvisited, key=lambda city: distance_matrix[current_city][city])
        
        # Add to path
        path.append(nearest_city)
        total_distance += distance_matrix[current_city][nearest_city]
        
        # Update state
        unvisited.remove(nearest_city)
        current_city = nearest_city
    
    # Return to start
    total_distance += distance_matrix[current_city][start_city]
    path.append(start_city)
    
    return path, total_distance

@time_function
def tsp_greedy_2opt(distance_matrix: List[List[float]], start_city: int = 0) -> Tuple[List[int], float]:
    """
    Solve TSP using greedy nearest neighbor + 2-opt improvement
    
    Args:
        distance_matrix: 2D matrix of distances between cities
        start_city: Starting city index
    
    Returns:
        Tuple of (path, total_distance)
    """
    # Get initial greedy solution
    path, _ = tsp_greedy(distance_matrix, start_city)
    
    # Remove the return to start for 2-opt
    if path and path[-1] == path[0]:
        path = path[:-1]
    
    # Apply 2-opt improvement
    improved = True
    while improved:
        improved = False
        best_distance = calculate_path_distance(path, distance_matrix)
        
        for i in range(len(path)):
            for j in range(i + 2, len(path) + 1):
                # Try 2-opt swap
                new_path = path[:i] + path[i:j][::-1] + path[j:]
                new_distance = calculate_path_distance(new_path, distance_matrix)
                
                if new_distance < best_distance:
                    path = new_path
                    best_distance = new_distance
                    improved = True
                    break
            if improved:
                break
    
    # Add return to start
    total_distance = best_distance + distance_matrix[path[-1]][path[0]]
    path.append(path[0])
    
    return path, total_distance

def calculate_path_distance(path: List[int], distance_matrix: List[List[float]]) -> float:
    """Calculate total distance of a path"""
    if len(path) < 2:
        return 0
    
    total = 0
    for i in range(len(path) - 1):
        total += distance_matrix[path[i]][path[i + 1]]
    return total

@time_function
def tsp_greedy_closest_insertion(distance_matrix: List[List[float]], start_city: int = 0) -> Tuple[List[int], float]:
    """
    Solve TSP using closest insertion heuristic
    
    Args:
        distance_matrix: 2D matrix of distances between cities
        start_city: Starting city index
    
    Returns:
        Tuple of (path, total_distance)
    """
    n = len(distance_matrix)
    if n == 0:
        return [], 0
    
    if n == 1:
        return [0], 0
    
    # Start with a tour of 2 cities
    unvisited = set(range(n)) - {start_city}
    nearest_city = min(unvisited, key=lambda city: distance_matrix[start_city][city])
    
    path = [start_city, nearest_city, start_city]
    unvisited.remove(nearest_city)
    
    # Insert remaining cities
    while unvisited:
        best_city = None
        best_position = None
        best_increase = float('inf')
        
        # Find best city to insert and best position
        for city in unvisited:
            for i in range(len(path) - 1):
                # Calculate cost increase
                old_cost = distance_matrix[path[i]][path[i + 1]]
                new_cost = distance_matrix[path[i]][city] + distance_matrix[city][path[i + 1]]
                increase = new_cost - old_cost
                
                if increase < best_increase:
                    best_increase = increase
                    best_city = city
                    best_position = i + 1
        
        # Insert the best city
        path.insert(best_position, best_city)
        unvisited.remove(best_city)
    
    # Calculate total distance
    total_distance = calculate_path_distance(path, distance_matrix)
    
    return path, total_distance
