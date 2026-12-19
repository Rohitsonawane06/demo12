# reduce() tasks
# Task 13: Calculate the sum
# Import reduce from functools. Use reduce() and a lambda function to calculate the sum of all numbers.
# Input: numbers = [10, 20, 30, 40, 50]
from functools import reduce
numbers = [10, 20, 30, 40, 50]
result=lambda x,y :x+y
print(reduce(result,numbers))