# Task 10: Convert names to uppercase
# Use map() to convert every name in the list to uppercase.
# Input: names = ["amit", "priya", "rohan", "neha"]
# Expected output: ["AMIT", "PRIYA", "ROHAN", "NEHA"]

names = ["amit", "priya", "rohan", "neha"]
upper1=lambda x: x.upper()
print(list(map(upper1,names)))