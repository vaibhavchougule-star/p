"""

PROBLEM STATEMENT:
a. If basic salary is input, and DA is 50% while HRA is 20%, calculate gross salary. [cite: 1]
b. Use statistics module to calculate mean, median, and mode of a list. [cite: 1]
c. Store student records (Roll, Name, Marks) in students.txt. Add, display, and search by Roll Number. [cite: 1]

ALGORITHMS:
1a: Input basic salary. Calculate DA = 0.5 * basic, HRA = 0.2 * basic. Add all for gross.
1b: Import statistics. Apply mean(), median(), and mode() functions to a list of numbers.
1c: Create functions to open file in 'a' (append) mode to add, 'r' (read) mode to display, and 'r' mode with a loop to search and match roll numbers.

VIVA TIPS:
- Know why we use float() for salary (to handle decimals).
- Understand file modes: 'a' adds to the end without deleting old data, 'w' overwrites, 'r' reads.
"""

# --- 1a. Calculate Gross Salary ---
basic_salary = float(input("Enter basic salary: "))
da = basic_salary * 0.50
hra = basic_salary * 0.20
gross_salary = basic_salary + da + hra
print(f"Gross Salary: {gross_salary}\n")

# --- 1b. Mean, Median, Mode ---
import statistics
numbers = [10, 20, 20, 30, 40]
print("Mean:", statistics.mean(numbers))
print("Median:", statistics.median(numbers))
print("Mode:", statistics.mode(numbers))
print() # empty line for formatting

# --- 1c. File Handling (students.txt) ---
def add_record(roll, name, marks):
    with open("students.txt", "a") as file:
        file.write(f"{roll},{name},{marks}\n")
    print("Record added!")

def display_records():
    try:
        with open("students.txt", "r") as file:
            print("\nAll Records:\n" + file.read())
    except FileNotFoundError:
        print("File not found. Add a record first.")

def search_record(search_roll):
    try:
        with open("students.txt", "r") as file:
            for line in file:
                data = line.strip().split(',')
                if data[0] == search_roll:
                    print("Found Student:", line.strip())
                    return
            print("Student not found.")
    except FileNotFoundError:
        print("File not found.")

# Example Usage for 1c (Uncomment to test in VS Code):
# add_record("101", "Alice", "85")
# display_records()
# search_record("101")