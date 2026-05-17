"""

PROBLEM STATEMENT:
a. Use os module: Get current directory, list files, create new directory. [cite: 3]
b. Student class (name, roll_number, marks) with input and display methods. Create multiple objects. [cite: 3]

ALGORITHMS:
14a: Import os. Use getcwd(), listdir(), and mkdir(). Wrap mkdir in try-except to avoid crash if it exists.
14b: Create class with input_data() and display() methods. Store objects in a list and loop through them.

VIVA TIPS:
- os module interacts with the Operating System (folders, paths, system commands).
- Avoid putting input() inside __init__; it's better to use a separate method like input_data() for cleanliness.
"""

# --- 14a. OS Module ---
import os

print("Current Working Directory:", os.getcwd())
print("Files in Directory:", os.listdir()[:5]) # Showing only first 5 to keep terminal clean

try:
    os.mkdir("test_directory")
    print("Directory 'test_directory' created successfully.")
except FileExistsError:
    print("Directory 'test_directory' already exists.")
print()

# --- 14b. Student Class (Multiple Objects) ---
class Student:
    def input_data(self):
        # Taking inputs directly in a method
        self.name = input("Enter Name: ")
        self.roll = input("Enter Roll Number: ")
        self.marks = input("Enter Marks: ")
        
    def display(self):
        print(f"Name: {self.name}, Roll: {self.roll}, Marks: {self.marks}")

# Simulating 2 students
students = []
for i in range(2):
    print(f"\n--- Entering data for Student {i+1} ---")
    s = Student()
    s.input_data()
    students.append(s)
    
print("\n--- All Student Details ---")
for s in students:
    s.display()