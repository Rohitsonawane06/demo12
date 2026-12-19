# Task 18: Find the total of passing marks
# Use filter() to keep marks greater than or equal to 40. Then use reduce() to calculate the total of those passing marks.
# Handle the case where no marks pass.
# Input: marks = [25, 40, 55, 32, 80, 19]
# Expected output: 175

from functools import reduce
marks = [25, 40, 55, 32, 80, 19]
result_1=lambda x :x>35
result_2=lambda x,y:x+y
print(reduce(result_2,list(filter(result_1,marks))))