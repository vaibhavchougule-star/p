"""

PROBLEM STATEMENT:
a. Check if string is palindrome (ignore case). [cite: 1]
b. List operations: Add, remove, modify, sort (asc/desc), max, min, sum, remove duplicates, slice. [cite: 1]
c. Check if a matrix is symmetric. [cite: 1]

ALGORITHMS:
5a: Convert string to lowercase. Compare it with its reverse using slicing [::-1].
5b: Use built-in list methods like append(), remove(), sort(). Use indexing for slicing [start:stop].
5c: A matrix is symmetric if matrix[i][j] equals matrix[j][i] for all elements.

VIVA TIPS:
- [::-1] is string/list slicing used to step backward and reverse.
- symmetric matrices must be square (rows = cols).
"""

# --- 5a. Palindrome String ---
text = input("Enter a string to check palindrome: ")
# .lower() ignores case, [::-1] reverses it
is_palindrome = text.lower() == text.lower()[::-1] 
print(f"Is '{text}' a palindrome? {is_palindrome}\n")

# --- 5b. List Operations ---
nums = [10, 5, 20, 15, 5]
nums.append(30)         # Add
nums.remove(5)          # Remove first occurrence
nums[0] = 99            # Modify

nums.sort()             # Ascending
print("Sorted Asc:", nums)
nums.sort(reverse=True) # Descending
print("Sorted Desc:", nums)

print(f"Max: {max(nums)}, Min: {min(nums)}, Sum: {sum(nums)}")
print("No Duplicates:", list(set(nums)))
print("Sliced List (index 1 to 3):", nums[1:4]) # Slicing
print()

# --- 5c. Symmetric Matrix ---
matrix = [[1, 2], 
          [2, 1]]

is_symmetric = True
for i in range(len(matrix)):
    for j in range(len(matrix)):
        if matrix[i][j] != matrix[j][i]:
            is_symmetric = False
            
print("Is Matrix Symmetric?", is_symmetric)