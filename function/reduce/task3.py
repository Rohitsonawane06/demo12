# Task 15: Find the maximum value
# Use reduce() to find the largest number. Do not use the built-in max() function.
# Input: numbers = [45, 12, 89, 34, 67]
# Expected output: 89
from functools import reduce
numbers = [45, 12, 89, 34, 67]
result=lambda x,y :x if x>y else y
print(reduce(result,numbers))