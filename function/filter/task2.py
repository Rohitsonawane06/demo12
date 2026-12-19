# Task 6: Find passing marks
# Use filter() to select marks greater than or equal to 40.
# Input: marks = [35, 67, 28, 90, 40, 19, 72]
# Expected output: [67, 90, 40, 72]

marks = [35, 67, 28, 90, 40, 19, 72]
pass_marks=lambda x :x >35
result=list(filter(pass_marks,marks))
print(result) 

