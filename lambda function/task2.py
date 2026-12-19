# Task 2: Find the larger number
# Create a lambda function that accepts two numbers and returns the larger value. If both are equal, return either value.
max_number=lambda a,b : a if a >b else b
print(max_number(22,12))