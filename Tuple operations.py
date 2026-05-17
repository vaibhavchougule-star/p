"""

PROBLEM STATEMENT:
a. Tuple operations: index, count, convert to list to modify, back to tuple. [cite: 3]
b. Copy contents of source.txt to destination.txt. Handle FileNotFoundError. [cite: 3]

ALGORITHMS:
13a: Use .index() and .count(). Use list() to cast tuple to list, modify, then use tuple() to cast back.
13b: Use try-except. Open source in 'r', read it to a variable, open dest in 'w', write the variable.

VIVA TIPS:
- Tuples are IMMUTABLE (cannot be changed). To modify them, you must convert to a list first.
"""

# --- 13a. Tuple Operations ---
tup = (10, "Hello", 3.14, 10, True)

print("Index of 'Hello':", tup.index("Hello"))
print("Occurrences of 10:", tup.count(10))

# Modification workaround
print("Original Tuple:", tup)
temp_list = list(tup)           # Convert to list
temp_list.append("New Element") # Modify list
tup = tuple(temp_list)          # Convert back to tuple
print("Modified Tuple:", tup)
print()

# --- 13b. Copy File Contents ---
# Create source.txt for testing
with open("source.txt", "w") as f: f.write("Data to be copied.")

try:
    with open("source.txt", "r") as src:
        data = src.read()
        with open("destination.txt", "w") as dest:
            dest.write(data)
    print("File copied successfully to destination.txt")
except FileNotFoundError:
    print("Error: source.txt does not exist!")