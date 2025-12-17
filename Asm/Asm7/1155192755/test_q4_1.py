import pytest
import math
from asg_7_island_simulation import Island, euclidean_distance

def test_euclidean_distance():
    # Test a triangle with sides: 3,4,5
    island_a = Island(0.0, 0.0)
    island_b = Island(3.0, 4.0)
    
    distance = euclidean_distance(island_a, island_b)
    
    # Check whether the distance is 5.0
    assert math.isclose(distance, 5.0, rel_tol=1e-9), f"Expected 5.0, got {distance}"