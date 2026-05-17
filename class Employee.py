"""
PROBLEM STATEMENT:
a. Implement exception handling for invalid inputs or missing files. [cite: 1]
b. Define class Employee (emp_id, name, salary). Use constructor to initialize and destructor that prints a message when deleted. Create and delete objects. [cite: 1]

ALGORITHMS:
2a: Use 'try' block for code that might fail. Use 'except ValueError' for bad input and 'except FileNotFoundError' for missing files.
2b: Create class with __init__ (constructor) to set variables and __del__ (destructor) with a print statement. Use 'del' keyword to trigger destructor.

VIVA TIPS:
- 'try' tests the code, 'except' catches the error so the program doesn't crash abruptly.
- __init__ is called automatically when an object is made. __del__ cleans up memory when it's deleted.
"""

# --- 2a. Exception Handling ---
try:
    num = int(input("Enter a number (try entering text to see the error): "))
    with open("this_file_does_not_exist.txt", "r") as f:
        print(f.read())
except ValueError:
    print("Error: Invalid input. You must enter an integer.")
except FileNotFoundError:
    print("Error: The requested file was not found.")
print()

# --- 2b. Class Employee (Constructor & Destructor) ---
class Employee:
    def __init__(self, emp_id, name, salary): # Constructor
        self.emp_id = emp_id
        self.name = name
        self.salary = salary
        print(f"Constructor called: Employee {self.name} created.")

    def __del__(self): # Destructor
        print(f"Destructor called: Employee {self.name} is deleted.")

emp1 = Employee(1, "Vaibhav", 50000)
del emp1 # Manually delete to trigger destructor immediately