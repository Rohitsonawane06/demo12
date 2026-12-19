# Task 12: Extract first characters
# Use map() to create a list containing the first character of each word.
# Input: words = ["Python", "Django", "Pandas", "Machine"]
# Expected output: ["P", "D", "P", "M"]

words = ["Python", "Django", "Pandas", "Machine"]
result=lambda x : x[0].upper()
print(list(map(result,words)))