# Task 4: Check whether a word starts with a vowel
# Write a lambda function that receives a word and returns True if its first character is a vowel (a, e, i, o, u), otherwise
# False. Make the check case-insensitive.
# Input: word = "Orange"
# Expected output: True

vowels=lambda x:True  if x[0] in ['a','e','o','u'] else False
print(vowels('apple'))