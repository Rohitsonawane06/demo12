# Task 9: Double every number
# Use map() and lambda to multiply every number by 2.
# Input: numbers = [2, 5, 8, 10, 15]
# Expected output: [4, 10, 16, 20, 30]

numbers = [2, 5, 8, 10, 15]
multiply=lambda x :x*2
print(list(map(multiply,numbers)))