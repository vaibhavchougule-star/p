"""

PROBLEM STATEMENT:
a. File handling: Write text, read it, append text, and read again. [cite: 2]
b. Filter even numbers from a list using filter() and a lambda function. [cite: 2]

ALGORITHMS:
8a: Open with 'w' to write. Open with 'r' to read. Open with 'a' to append. Use 'with' so file closes automatically.
8b: Lambda function returns True if x % 2 == 0. filter() applies this to the list.

VIVA TIPS:
- A lambda function is an anonymous, one-line function used for short tasks.
- filter() takes two arguments: a function (like lambda) and a list.
"""

# --- 8a. File Read/Write/Append ---
file_name = "example.txt"

# Write
with open(file_name, "w") as f:
    f.write("First year B.Tech CSE is fun.\n")

# Read
with open(file_name, "r") as f:
    print("After Write:\n" + f.read())

# Append
with open(file_name, "a") as f:
    f.write("Learning Python for practicals.\n")

# Read Again
with open(file_name, "r") as f:
    print("After Append:\n" + f.read())

# --- 8b. filter() and lambda ---
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# filter keeps elements where the lambda returns True
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("Filtered Even Numbers:", even_numbers)