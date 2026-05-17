"""
PROBLEM STATEMENT:
a. Create two sets. Perform union, intersection, difference, symmetric difference. Check subset/superset. Remove list duplicates using set. Find common elements between two lists. [cite: 1]
b. Find the sum of all even numbers between 1 and 100. [cite: 1]
c. Use a while loop to reverse a given number. [cite: 1]

ALGORITHMS:
3a: Use set operators (|, &, -, ^). Convert list to set with set() to remove duplicates.
3b: Loop 1 to 100. If num % 2 == 0, add to a total sum.
3c: Using while loop, extract last digit with (num % 10), append to reversed variable (rev = rev * 10 + digit), remove last digit with (num // 10).

VIVA TIPS:
- Sets do not allow duplicate values and are unordered.
- // is floor division; it divides and removes the decimal.
"""

# --- 3a. Set Operations ---
setA = {1, 2, 3, 4}
setB = {3, 4, 5, 6}

print("Union (|):", setA | setB)            
print("Intersection (&):", setA & setB)     
print("Difference (A-B):", setA - setB) 
print("Symmetric Diff (^):", setA ^ setB)   

print("Is A subset of B?", setA.issubset(setB))

# Remove duplicates from list
my_list = [1, 2, 2, 3, 3]
print("List without duplicates:", list(set(my_list)))

# Common elements in two lists
list1, list2 = [1, 2, 3], [2, 3, 4]
print("Common elements:", list(set(list1) & set(list2)))
print()

# --- 3b. Sum of Even Numbers (1 to 100) ---
total_evens = sum(i for i in range(1, 101) if i % 2 == 0)
print("Sum of even numbers (1-100):", total_evens)
print()

# --- 3c. Reverse a Number (While Loop) ---
num = int(input("Enter a number to reverse: "))
rev = 0
while num > 0:
    digit = num % 10      # Extract last digit
    rev = rev * 10 + digit # Shift left and add digit
    num = num // 10       # Remove last digit
print("Reversed Number:", rev)