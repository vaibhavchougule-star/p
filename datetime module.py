"""

PROBLEM STATEMENT:
a. Use datetime module: current date/time, difference between two dates. [cite: 2]
b. Read story.txt, split into words, count frequency, display in descending order. [cite: 2]

ALGORITHMS:
12a: Import datetime. Use datetime.now(). Subtract two datetime objects to get a timedelta.
12b: Read file, split by spaces. Use dictionary to count. Sort dictionary items by value using sorted() and lambda, with reverse=True.

VIVA TIPS:
- date2 - date1 returns a timedelta object, which has a .days attribute.
- sorted() can sort dictionary items based on custom keys (like sorting by the value instead of the dictionary key).
"""

# --- 12a. Datetime Module ---
from datetime import datetime

now = datetime.now()
print("Current Date & Time:", now)

date1 = datetime(2025, 1, 1)
date2 = datetime(2025, 12, 31)
difference = date2 - date1
print(f"Difference between {date2.date()} and {date1.date()} is {difference.days} days.\n")

# --- 12b. Word Frequency (Descending Order) ---
# First, let's create a dummy story.txt for testing
with open("story.txt", "w") as f:
    f.write("apple banana apple orange banana apple")

freq = {}
with open("story.txt", "r") as f:
    words = f.read().split()
    for word in words:
        freq[word] = freq.get(word, 0) + 1 # Add 1, default to 0 if not exists

# Sort by value (x[1]), reverse=True for descending
sorted_freq = dict(sorted(freq.items(), key=lambda x: x[1], reverse=True))

print("Word Frequencies in Descending Order:")
for w, count in sorted_freq.items():
    print(f"{w}: {count}")