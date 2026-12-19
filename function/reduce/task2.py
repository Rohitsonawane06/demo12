# Task 14: Calculate the product
# Use reduce() to multiply all values in the list and return one final product.
# Input: numbers = [2, 3, 4, 5]
# Expected output: 120
from functools import reduce
numbers = [2, 3, 4, 5]
result=lambda x,y:x*y
print(reduce(result,numbers))