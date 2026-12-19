# Task 5: Filter even numbers
# Use filter() with a lambda function to create a list containing only even numbers.
# Input: numbers = [12, 7, 9, 20, 33, 44, 51, 60]
# Expected output: [12, 20, 44, 60]

number=[12, 7, 9, 20, 33, 44, 51, 60]
even=lambda x :x%2==0
even_l=list(filter(even,number))
print(even_l)