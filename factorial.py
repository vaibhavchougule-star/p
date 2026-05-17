"""

PROBLEM STATEMENT:
a. Calculate factorial using recursion. [cite: 2]
b. Base class Shape with area(). Derived classes Circle and Rectangle implementing their own area(). [cite: 2]

ALGORITHMS:
7a: Function calls itself. Base case: if n == 1 or 0, return 1. Else return n * factorial(n-1).
7b: Shape has empty method using 'pass'. Circle uses pi*r^2. Rectangle uses l*w.

VIVA TIPS:
- Recursion MUST have a base case to stop, otherwise it causes an infinite loop (RecursionError).
- This class example demonstrates Polymorphism / Method Overriding.
"""

# --- 7a. Factorial (Recursion) ---
def factorial(n):
    if n == 0 or n == 1: # Base case
        return 1
    return n * factorial(n - 1) # Recursive call

num = 5
print(f"Factorial of {num} is {factorial(num)}\n")

# --- 7b. Inheritance & Polymorphism ---
class Shape:
    def area(self):
        pass # To be overridden

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14159 * (self.radius ** 2)

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(self):
        return self.length * self.width

c = Circle(5)
r = Rectangle(4, 6)
print("Circle Area:", c.area())
print("Rectangle Area:", r.area())