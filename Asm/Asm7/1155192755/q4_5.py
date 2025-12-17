import math
from typing import List, Tuple
from asg_7_island_simulation import Island, generate_islands, tour_length

def optimized_nearest_neighbor_tour(islands: List[Island], start: int) -> List[int]:
    # Optimized version of nearest neighbor tour
    n = len(islands)
    if n == 0:
        return []
    
    # 1st Optimization: Extract coordinates to avoid method calls in loop
    # Store as list of tuples (x, y) for faster access
    coords = [(isl.get_location_x(), isl.get_location_y()) for isl in islands]
    
    unvisited = set(range(n))
    tour = [start]
    unvisited.remove(start)
    current = start
    
    # Fetch current coordinates
    curr_x, curr_y = coords[start]

    while unvisited:
        # Initialize nearest city to -1
        nearest_city = -1
        # Initialize minimum distance to infinity
        min_dist_sq = float('inf')
        
        # 2nd & 3rd Optimization: Manual loop with Squared Euclidean Distance
        # Avoids lambda overhead and math.hypot overhead (no need to calculate the square root)
        for candidate in unvisited:
            cand_x, cand_y = coords[candidate]
            # Calculate squared distance
            dist_sq = (curr_x - cand_x)**2 + (curr_y - cand_y)**2
            
            if dist_sq < min_dist_sq:
                min_dist_sq = dist_sq
                nearest_city = candidate
        
        tour.append(nearest_city)
        unvisited.remove(nearest_city)
        current = nearest_city
        curr_x, curr_y = coords[current]
        
    return tour

def run_optimized_simulation(n=10000):
    # Setup data exactly like the original with 10000 islands
    islands = generate_islands(n, (0.0, 1000.0), (0.0, 1000.0), 42)
    tour = optimized_nearest_neighbor_tour(islands, 0)
    return tour