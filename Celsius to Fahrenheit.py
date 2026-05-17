"""

PROBLEM STATEMENT:
a. List comprehension to convert Celsius to Fahrenheit. [cite: 1]
b. Dictionary for student details. Add, update, delete. Iterate keys/values/items. [cite: 1]
c. Count frequency of words in a string using a dictionary. [cite: 1]

ALGORITHMS:
6a: Formula is (C * 9/5) + 32. Put this inside [expression for item in list].
6b: Create dict. Use dict[key] = value to add/update. Use 'del dict[key]' to remove. Loop with .items().
6c: Split string by spaces. Loop through words. If word in dict, add 1. Else, set to 1.

VIVA TIPS:
- List comprehension is a faster, one-line way to write a 'for' loop that builds a list.
- Dictionaries store data in key-value pairs. Keys must be unique.
"""

# --- 6a. Celsius to Fahrenheit (List Comprehension) ---
celsius = [0, 10, 20, 30, 40]
fahrenheit = [(c * 9/5) + 32 for c in celsius]
print("Celsius:", celsius)
print("Fahrenheit:", fahrenheit, "\n")

# --- 6b. Dictionary Operations ---
student = {"name": "Vaibhav", "roll": "101"}

student["marks"] = 90      # Add
student["marks"] = 95      # Update
student["age"] = 19        # Add another
del student["age"]         # Delete

print("Iterating Dictionary:")
for key, value in student.items():
    print(f"{key} -> {value}")
print()

# --- 6c. Word Frequency ---
text = "code sleep code repeat"
freq = {}

for word in text.split(): # Splits by space
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

print("Word Frequencies:", freq)