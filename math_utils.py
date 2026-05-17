"""

PROBLEM STATEMENT:
a. Create custom module math_utils (add, sub, mul, div) and import it. [cite: 3]
b. Function taking a list and returning largest and smallest elements. [cite: 3]

ALGORITHMS:
15a: In VS Code, you normally put the functions in a separate file (math_utils.py). For this single block demo, I'll show how to create that file using python, then import it dynamically.
15b: Use min(lst) and max(lst) and return them separated by a comma (returns as a tuple).

VIVA TIPS:
- A module is simply a Python file containing functions and variables.
- Returning multiple values separated by commas automatically packs them into a tuple.
"""

# --- 15a. Custom Module ---
# Creating the module file via code (so you can run this in one go)
with open("math_utils.py", "w") as f:
    f.write("def add(a,b): return a+b\n")
    f.write("def sub(a,b): return a-b\n")
    f.write("def mul(a,b): return a*b\n")
    f.write("def div(a,b): return a/b if b!=0 else 'Error'\n")

# Now import it just like a normal library
import math_utils

print("Add via custom module:", math_utils.add(10, 5))
print("Mul via custom module:", math_utils.mul(10, 5))
print()

# --- 15b. Min/Max from List ---
def get_extremes(lst):
    return min(lst), max(lst) # Returns a tuple

numbers = [42, 12, 89, 4, 34]
smallest, largest = get_extremes(numbers)
print(f"List: {numbers}")
print(f"Smallest: {smallest}, Largest: {largest}")