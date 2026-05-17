"""
====================================================================
PYTHON EXAM VIVA CHEAT SHEET 
(Most likely questions from the External Examiner based on your lab codes)
====================================================================
"""

# ==========================================
# 1. DATA STRUCTURES (Lists, Tuples, Sets, Dicts)
# ==========================================

"""
Q: What is the main difference between a List and a Tuple?
A: Lists use [] and are MUTABLE (can be changed after creation). 
   Tuples use () and are IMMUTABLE (cannot be changed). Tuples are faster.

Q: How did you remove duplicates from a list in your code?
A: By converting the list to a set using `set()`. Sets are unordered 
   collections that do not allow duplicate values. 
   Example: list(set([1, 2, 2, 3])) becomes [1, 2, 3].

Q: What is a Dictionary?
A: A dictionary stores data in key-value pairs using {}. 
   Keys must be unique and immutable (like strings or numbers).

Q: What does [::-1] do when checking for a palindrome?
A: It is string slicing. The syntax is [start:stop:step]. 
   A step of -1 tells Python to read the string backwards, effectively reversing it.
"""

# ==========================================
# 2. FILE HANDLING
# ==========================================

"""
Q: What is the difference between 'w' and 'a' mode in file handling?
A: 'w' (write) completely overwrites the file. If the file has data, it gets deleted.
   'a' (append) adds new data to the very end of the existing file without deleting anything.

Q: Why do we use the `with open(...)` statement instead of just `file = open(...)`?
A: The `with` statement automatically closes the file when the block of code finishes, 
   even if an error occurs. It prevents memory leaks.

Q: What happens if you open a file in 'r' (read) mode and the file doesn't exist?
A: Python throws a FileNotFoundError. We handle this using a try-except block.

Q: What is a CSV file?
A: CSV stands for Comma Separated Values. It is a plain text file format used 
   to store tabular data (like spreadsheets or databases).
"""

# ==========================================
# 3. OBJECT ORIENTED PROGRAMMING (OOP)
# ==========================================

"""
Q: What is the purpose of __init__ in your Employee class?
A: `__init__` is a Constructor. It is called automatically the exact moment an 
   object is created to initialize its attributes.

Q: What does the word `self` mean in class methods?
A: `self` represents the current instance (object) of the class. It allows us to 
   access variables and methods belonging to that specific object.

Q: In your BankAccount code, why did you use double underscores (__) like __balance?
A: That is called Name Mangling or Encapsulation. It makes the variable "private" 
   so it cannot be accidentally modified from outside the class.

Q: Explain Inheritance from your Manager/Employee code.
A: Inheritance allows a child class (Manager) to inherit attributes and methods 
   from a parent class (Employee), promoting code reusability. 
   `super().__init__()` is used to call the parent's constructor.

Q: What is Method Overriding (Polymorphism)?
A: It's when a child class (like Circle) provides its own specific implementation 
   for a method that is already defined in its parent class (like Shape's area() method).
"""

# ==========================================
# 4. FUNCTIONS, LOOPS & EXCEPTION HANDLING
# ==========================================

"""
Q: What is a lambda function?
A: A lambda function is a small, anonymous function written in a single line. 
   We used it with filter(): `lambda x: x % 2 == 0`.

Q: What is the difference between filter() and reduce()?
A: `filter()` keeps items in a list that meet a certain condition.
   `reduce()` applies a calculation to pairs of items in a list to reduce 
   the whole list down to a single value (like calculating a total sum).

Q: What is Recursion and what is its biggest danger?
A: Recursion is when a function calls itself (like in the factorial code). 
   The danger is an infinite loop (RecursionError) if you forget to write a "Base Case" to stop it.

Q: Why do we use try-except blocks?
A: To handle runtime errors (Exceptions) gracefully. Instead of the program 
   crashing and showing ugly red text, we can print a user-friendly error message.

Q: What is the difference between / and // in Python?
A: `/` is normal division and returns a float (e.g., 5 / 2 = 2.5).
   `//` is floor division; it drops the decimal (e.g., 5 // 2 = 2). We used `// 10` to reverse numbers.
"""