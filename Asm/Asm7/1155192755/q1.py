class DevelFruit:
    """
    Base class representing Devel Fruits.
    Stores only coordinates to minimize memory footprint (8 bytes per instance).
    """
    __slots__ = ('_location_x', '_location_y')

    def __init__(self, location_x: float, location_y: float):
        self._location_x = location_x
        self._location_y = location_y

    def get_genus(self) -> str:
        raise NotImplementedError

    def get_subspecies(self) -> str:
        raise NotImplementedError

    def get_power(self) -> str:
        raise NotImplementedError

    def get_location_x(self) -> float:
        return self._location_x

    def get_location_y(self) -> float:
        return self._location_y

# Example Elemental Fruit Implementation
class AccessControlConfigurationFruit(DevelFruit):
    def get_genus(self) -> str:
        return "Elemental Fruit"
    
    def get_subspecies(self) -> str:
        return "Access Control Configuration Fruit"
    
    def get_power(self) -> str:
        return "Sets permissions to safeguard sensitive information"

# Example Transformation Fruit Implementation
class ModularComponentDesignFruit(DevelFruit):
    def get_genus(self) -> str:
        return "Transformation Fruit"
    
    def get_subspecies(self) -> str:
        return "Modular Component Design Fruit"
    
    def get_power(self) -> str:
        return "Breaks code into modular components for flexibility."

# Example Combat Fruit Implementation
class DistributedSystemManagementFruit(DevelFruit):
    def get_genus(self) -> str:
        return "Combat Skill Fruit"
    
    def get_subspecies(self) -> str:
        return "Distributed System Management Fruit"
    
    def get_power(self) -> str:
        return "Manages systems responding to real-time events and threats"