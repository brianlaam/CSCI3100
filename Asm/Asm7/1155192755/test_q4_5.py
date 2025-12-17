import pytest
from asg_7_island_simulation import model_tsp, generate_islands, nearest_neighbor_tour
from q4_5 import optimized_nearest_neighbor_tour

# Constants for benchmarking
N_ISLANDS = 10000 

# Benchmark the original implementation
def test_original_algorithm(benchmark):
    # Setup data
    islands = generate_islands(N_ISLANDS, (0.0, 1000.0), (0.0, 1000.0), 42)
    # Run the original implementation
    def run_original():
        return nearest_neighbor_tour(islands, 0)
        
    benchmark(run_original)

# Benchmark the optimized implementation
def test_optimized_algorithm(benchmark):
    # Setup data
    islands = generate_islands(N_ISLANDS, (0.0, 1000.0), (0.0, 1000.0), 42)
    # Run the optimized implementation
    def run_optimized():
        return optimized_nearest_neighbor_tour(islands, 0)
        
    benchmark(run_optimized)