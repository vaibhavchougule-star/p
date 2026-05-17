"""
PROBLEM STATEMENT:
a. Create a matrix. Add, subtract, find transpose, and multiply matrices. [cite: 1]
b. Generate a multiplication table for numbers from 1 to 10. [cite: 1]

ALGORITHMS:
4a: Represent matrices as nested lists. Use list comprehensions for compact addition/subtraction. Swap indices [j][i] for transpose. Use 3 nested loops for dot product multiplication.
4b: Use two nested 'for' loops (both range 1 to 11).

VIVA TIPS:
- A matrix in Python is just a list containing other lists (nested lists).
- Matrix multiplication requires the number of columns in A to match rows in B.
"""

# --- 4a. Matrix Operations ---
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

# Addition
add_mat = [[A[i][j] + B[i][j] for j in range(2)] for i in range(2)]
print("Matrix Addition:", add_mat)

# Subtraction
sub_mat = [[A[i][j] - B[i][j] for j in range(2)] for i in range(2)]
print("Matrix Subtraction:", sub_mat)

# Transpose of A
trans_A = [[A[j][i] for j in range(2)] for i in range(2)]
print("Transpose of A:", trans_A)

# Multiplication
mult_mat = [[0, 0], [0, 0]]
for i in range(len(A)):
    for j in range(len(B[0])):
        for k in range(len(B)):
            mult_mat[i][j] += A[i][k] * B[k][j]
print("Matrix Multiplication:", mult_mat)

# --- 4b. Multiplication Table (1 to 10) ---
print("\nMultiplication Tables (1-10):")
for i in range(1, 11):
    for j in range(1, 11):
        print(f"{i}x{j}={i*j}", end="\t")
    print() # New line after each table