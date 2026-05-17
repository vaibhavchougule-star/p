"""

PROBLEM STATEMENT:
a. Use random module: integer between two numbers, random float, random list element. [cite: 2]
b. CSV file (data.csv): Insert 5 records (ID, Name, Age), read/display contents, search by ID. [cite: 2]

ALGORITHMS:
11a: Import random. Use randint(), random(), and choice().
11b: Import csv. Use csv.writer() and writerows() to write a list of lists. Use csv.reader() to loop through rows.

VIVA TIPS:
- random.randint(a, b) includes both a and b.
- CSV stands for Comma Separated Values. It's standard for tabular data.
"""

# --- 11a. Random Module ---
import random

print("Random Integer (1-100):", random.randint(1, 100))
print("Random Float (0.0 to 1.0):", random.random())
print("Random List Element:", random.choice(["Python", "C++", "Java", "Ruby"]))
print()

# --- 11b. CSV File Handling ---
import csv

filename = "data.csv"
records = [
    ["ID", "Name", "Age"],
    ["1", "Alice", "20"],
    ["2", "Bob", "21"],
    ["3", "Charlie", "22"],
    ["4", "David", "20"],
    ["5", "Eve", "21"]
]

# Write to CSV
with open(filename, "w", newline='') as file:
    writer = csv.writer(file)
    writer.writerows(records)

# Read and Search CSV
search_id = "3"
print(f"--- Contents of {filename} ---")
with open(filename, "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row) # Display all
        
        # Search logic inside the read loop
        if row and row[0] == search_id:
            found_record = row

print(f"\nSearch Result for ID '{search_id}':", found_record)