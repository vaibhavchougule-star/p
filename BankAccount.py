"""

PROBLEM STATEMENT:
a. Use math module: square root, sine, cosine, tangent. [cite: 2]
b. BankAccount class with private attributes. Methods to deposit, withdraw (with validation), and display. [cite: 2]

ALGORITHMS:
10a: Import math. Use math.sqrt(), math.sin(), math.radians() to convert angles.
10b: Prefix variables with double underscores (__) to make them private. Check balance before withdrawal.

VIVA TIPS:
- The math trig functions expect radians, not degrees, so convert first using math.radians().
- Using '__' for private variables is called Encapsulation (hiding data from outside modification).
"""

# --- 10a. Math Module ---
import math

print("Square root of 25:", math.sqrt(25))

angle_degrees = 45
angle_radians = math.radians(angle_degrees) # Must convert to radians first
print(f"Sine of {angle_degrees}°:", math.sin(angle_radians))
print(f"Cosine of {angle_degrees}°:", math.cos(angle_radians))
print(f"Tangent of {angle_degrees}°:", math.tan(angle_radians))
print()

# --- 10b. Encapsulation (BankAccount) ---
class BankAccount:
    def __init__(self, acc_num, owner, balance=0):
        self.__account_number = acc_num # Private variable
        self.__owner_name = owner       # Private variable
        self.__balance = balance        # Private variable
        
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New Balance: {self.__balance}")
            
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew {amount}. New Balance: {self.__balance}")
        else:
            print("Transaction Failed: Insufficient funds!")
            
    def display(self):
        print(f"Account: {self.__account_number}, Owner: {self.__owner_name}, Balance: {self.__balance}")

acc = BankAccount("101010", "Vaibhav", 1000)
acc.deposit(500)
acc.withdraw(2000) # Should fail
acc.display()