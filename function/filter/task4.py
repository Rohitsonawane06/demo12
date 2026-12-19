# Task 8: Select positive values
# Use filter() to remove zero and negative values from the list.
# Input: values = [-5, 0, 12, -3, 8, 0, 21]
# Expected output: [12, 8, 21]

values = [-5, 0, 12, -3, 8, 0, 21]
postive_number=lambda x: x>0
print(list(filter(postive_number,values)))