import pytest
from asg_7_island_simulation import generate_islands

def test_generate_islands_success():
    # Test whether the function correctly generates the requested number of islands
    n = 5
    x_range = (0.0, 10.0)
    y_range = (0.0, 10.0)
    seed = 42
    
    islands = generate_islands(n, x_range, y_range, seed)
    
    # Check list length 
    assert len(islands) == n
    
    # Check whether the coordinates are within range
    for island in islands:
        assert x_range[0] <= island.get_location_x() <= x_range[1]
        assert y_range[0] <= island.get_location_y() <= y_range[1]

def test_generate_islands_spec_violation():
    """
    Demonstrates that the function does not conform to the specification "n>1"
    It allows n=1 without raising an error
    """
    n = 1  # Specification requires n>1
    x_range = (0.0, 10.0)
    y_range = (0.0, 10.0)
    seed = 42
    
    # This should theoretically raise an error or fail based on the docstring "n>1", but didnt
    islands = generate_islands(n, x_range, y_range, seed)
    
    # Check whether the code produce a output
    assert len(islands) == 1