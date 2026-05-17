"""

PROBLEM STATEMENT:
a. Use reduce to compute the sum of elements in a list. [cite: 2]
b. Multilevel inheritance: Person (name, age) -> Employee (emp_id, dept) -> Manager (team_size). [cite: 2]

ALGORITHMS:
9a: Import reduce from functools. Pass a lambda (x, y: x+y) and the list to it.
9b: Create classes. Use super().__init__() inside child constructors to pass variables up to the parent classes.

VIVA TIPS:
- reduce() applies a function cumulatively to list items (e.g., adding them all together into one single value).
- super() is used to access methods (like __init__) from the parent class.
"""

# --- 9a. reduce() for Sum ---
from functools import reduce

nums = [10, 20, 30, 40]
# lambda takes two running arguments and adds them
total_sum = reduce(lambda x, y: x + y, nums)
print(f"Sum of list using reduce: {total_sum}\n")

# --- 9b. Multilevel Inheritance ---
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Employee(Person):
    def __init__(self, name, age, emp_id, department):
        super().__init__(name, age) # Calls Person constructor
        self.emp_id = emp_id
        self.department = department

class Manager(Employee):
    def __init__(self, name, age, emp_id, department, team_size):
        super().__init__(name, age, emp_id, department) # Calls Employee constructor
        self.team_size = team_size

# Demonstrate usage
mgr = Manager("Alice", 35, "M01", "IT", 15)
print(f"Manager: {mgr.name}, Age: {mgr.age}")
print(f"ID: {mgr.emp_id}, Dept: {mgr.department}, Team Size: {mgr.team_size}")