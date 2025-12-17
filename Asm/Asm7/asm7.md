# CSCI3100: Software Engineering Assignment 7

## 1 Questions

Questions are formatted as “ **Q<number>** text [<number> marks]”. Answer in approximately 1-2 sentences with reasonable content for 5 marks, unless otherwise specified.

Rules:
- “Duck-typing” is prohibited.
- Built-in function cannot be overridden, except__init__().
- Only built-in libraries may be used.
- Pointers are not allowed.

You are a freelance developer who has heard the tale of the **Grand Line of Development**, a legendary route in the world of coding created by early developers to shape the future of software development. It is said that the Grand Line contains 10,000 islands, some of which are designed to test courage and restraint. Those who succeed in the challenges on these islands may receive a Devel Fruit (if any are available) — a fruit that grants special abilities to the eater but also takes something away. You believe that the Grand Line of Development is real, and one day you will discover the **Source** within it and become the **Software Development King**!

The intelligence about Devel Fruits that you have collected is as follows:

1. There are three genera: Elemental Fruit, Transformation Fruit, and Combat Skill Fruit.
2. For each genus, there are some subspecies,  in the format of: Subspecies | Power:

    **Elemental Fruit**
    - Access Control Configuration Fruit | Sets permissions to safeguard sensitive information
    - Code Integrity Assurance Fruit | Conducts regular reviews and CI/CD for safety.
    - Data Security Measures Fruit | Utilizes encryption and proofs to secure data.
    - Secure Development Practices Fruit | Involves coding techniques to protect against vulnerabilities.
    - Test-Driven Development Fruit | Ensures comprehensive coverage through automated tests

    **Transformation Fruit**
    - Continuous Integration/Continuous Deployment (CI/CD) Fruit | Facilitates recovery post-outages through automated pipelines
    - Data-Driven Decision Making Fruit** | Guides development through data analytics
    - Modular Component Design Fruit | Breaks code into modular components for flexibility.
    - Performance Optimization Fruit | Improves code performance while avoiding bloat.
    - Service Management with Orchestration Fruit | Manages services and containers using orchestration tools.

    **Combat Skill Fruit**
    - Distributed System Management Fruit | Manages systems responding to real-time events and threats
    - Feature Replication Fruit | Enhances product performance by replicating competitor features
    - Secure Protocol Implementation Fruit | Builds secure protocols to prevent breaches
    - Threat Protection Fruit | Implements measures against external security threats

3. The biological hierarchy of Devel Fruit is shown in the following tree diagram (incomplete):

    **Devel Fruit**

    |

    |------ Elemental Fruit ------ Access Control Configuration Fruit, Code Integrity Assurance Fruit, ...

    |

    |------ Transformation Fruit, ...

    |
    
    |------ Combat Skill Fruit, ... 

4. The power of a Devel Fruit is always associated with its subspecies.

5. The Grand Line of Development contains 1,000,000 Devel Fruits, but their taxonomic ranks (genera and subspecies) are not yet well-documented.

6. These fruits are distributed among 10,000 islands across the Grand Line of Development. Each of the islands has a pair of fixed coordinates(𝑥, 𝑦)represented as floating-point
numbers.

Before visiting the Grand Line of Development, you want to create a simulation program in Python to find the best islands for Devel Fruits. You want to model Devel Fruits with OOP.

A Devel Fruit must directly or indirectly contain the following attributes, with the exact types (in the format of Attribute | Type):
   - genus | str
   - subspecies | str
   - power | str
   - location_x | float
   - location_y float

Your computer has limited memory resources, so you must be very careful when designing your software. Some of the design considerations and constraints are listed below:
1. You can allocate at most 8,081,480 bytes of memory for storing all information of all 1,000,000 instances of Devil Fruits.
2. The memory requirements for major data types in your Python interpreter are as follows (in the format of: Type | Size | What is stored and where it is stored when defined as a data member in a class?) :
   - int | 4 bytes | The integer value is stored in the class
   - float | 4 bytes | The floating-point number is stored in the class.
   - str | (number of characters) bytes | The string value is stored in the class
   - Reference to an object | 4 bytes | The reference itself is stored in the class, but the actual object it points to is stored outside the class.
   - Container (e.g., array, list, dictionary) | 32 bytes for metadata + size of each element * number of elements | The reference to the container is stored in the class. The content of the container is stored outside the class

3. The size of an object is the total number of bytes used by all its data attributes. The functions do not contribute to the object’s size; they are considered zero-cost.

4. Inheritance has no memory overhead

5. An island can contain more than one Devel Fruit

6. Functions returning constants are considered as data member constants

Your initial design and implementation of the class that models the Devel Fruits is shown below:
```
**class** DevelFruit:
  """Class representing Devel Fruits."""
    **def** __init__(
      self, genus: str, subspecies: str, power: str, location_x: float, location_y: float):
      self._genus =genus
      self._subspecies =subspecies
      self._power =power
      self._location_x =location_x
      self._location_y =location_y

    **def** get_genus(self) -> str:
      **return** self._genus

    **def** get_subspecies(self) -> str:
      **return** self._subspecies

    **def** get_power(self) -> str:
      **return** self._power

    **def** get_location_x(self) -> float:
      **return** self._location_x

    **def** get_location_y(self) -> float:
      **return** self._location_y
```

Suppose you are instantiating a Modular Component Design Fruit at the location (22.396428, 114.109497):
```
# Sample code instantiates a Modular Component Design Fruit
  module_component_design_fruit = DevelFruit(
    "Transformation Fruit", # 20 bytes
    "Modular Component Design Fruit", # 30 bytes
    "Breaks code into modular components for flexibility.", # 52 bytes
    22.396428, # 4 bytes
    114.109497) # 4 bytes
```

The total number of bytes required to model this specific Devel Fruit instance is then 20 + 30 + 52 + 4 + 4 = 110 bytes. Based on the information of this instance, a total of around 110 × 1000000 = 110,000,000 bytes of memory are required for 1,000,000 Devel Fruits. This design does not fit your allocation limit for sure.

- Q1 Redesign class DevelFruit to ensure it fits within the memory limit. You can create new classes and modify class DevelFruit. However, the class name and the function signatures of the getter functions in class DevelFruit must remain the same. Draw the UML class diagram [30 marks].
- Q2 Implement the design in Q1. Save it inq1.py [30 marks]
- Q3 How many bytes are required for 1,000,000 Devel Fruits according to your design and implementation? Please show how it is calculated. [10 marks]
- Q4 Consider the following code for simulating a visit to the islands in the Grand Line of Development (asg_7_island_simulation.py): (Note: I understand this piece of code looks frightening. I’m super worried about it too. However, we don’t really need to understand the algorithm. So please relax.)
  - Q4.1 Write one pytest test case for testing the function euclidean_distance(). Save the code as test_q4_1.py. [10 marks]
  - Q4.2 Write two pytest test cases for testing the function generate_islands(), taking the function’s comments into account: One case to show the current implementation works as expected; and another case to show the function does not conform with the specification. Save the code as test_q4_2.py. [20 marks]
  - Q4.3 Give two reasons why the function generate_islands() requires the parameter seed. [20 marks]
  - Q4.4 The function make_distance_func() is a function that essentially outputs the function euclidean_distance(). Give one reason why euclidean_distance() is not directly used. [10 marks]
  - Q4.5 Show how you can make the code run faster for running the simulation for 10,000 islands. Please save the improved version inq4_5.py [30 marks]. Place the pytest benchmarking functions in test_q4_5.py [30 marks]. Also, show the benchmarking results using pytest-benchmark. [10 marks]
  - Q4.6 Explain how the implementation exchanges speed for memory (because your computer has limited memory resources). Hint: documentation in the code is useful, look for keywords like “memory” and “allocate.” [20 marks]