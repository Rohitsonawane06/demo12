# Task 17: Filter and then square
# First use filter() to select only even numbers. Then use map() to calculate the square of each selected number. Use
# lambda in both operations.
# Input: numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# Expected output: [4, 16, 36, 64]

numbers = [1, 2, 3, 4, 5, 6, 7, 8]
result_1=lambda x :  x%2==0
result_2=lambda x:x**2
print(list(filter(result_1,list(map(result_2,numbers)))))

