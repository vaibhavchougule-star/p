"""

PROBLEM STATEMENT:
a. Function to check if a number is prime. [cite: 3]
b. Lambda function to calculate square of a number. [cite: 3]
c. Input 5 subjects' marks, calculate aggregate and percentage (max 100 each). [cite: 3]

ALGORITHMS:
16a: Loop from 2 to (n//2). If n % i == 0, it's not prime.
16b: square = lambda x: x ** 2.
16c: Add 5 inputs. Aggregate = sum. Percentage = (sum / 500) * 100.

VIVA TIPS:
- A prime number is only divisible by 1 and itself. We only need to check divisors up to half the number (n//2) for optimization.
"""

# --- 16a. Prime Number Check ---
def is_prime(n):
    if n <= 1: 
        return False
    for i in range(2, (n // 2) + 1):
        if n % i == 0:
            return False # Divisible by something else
    return True

num = 17
print(f"Is {num} a prime number? {is_prime(num)}\n")

# --- 16b. Lambda Square ---
square = lambda x: x ** 2
print("Square of 8 using lambda:", square(8))
print()

# --- 16c. Aggregate Marks & Percentage ---
print("Enter marks for 5 subjects (out of 100):")
# Using a list comprehension to get 5 inputs quickly
marks = [float(input(f"Subject {i+1}: ")) for i in range(5)]

aggregate = sum(marks)
percentage = (aggregate / 500.0) * 100

print(f"\nAggregate Marks: {aggregate} / 500")
print(f"Percentage: {percentage:.2f}%")