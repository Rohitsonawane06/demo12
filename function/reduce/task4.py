# Task 16: Join words into a sentence
# Use reduce() to combine all words into one string with a single space between words.
# Input: words = ["Python", "is", "easy", "to", "learn"]
# Expected output: "Python is easy to learn"




from functools import reduce
words = ["Python", "is", "easy", "to", "learn"]
result=lambda x,y :x + " "+y
print(reduce(result,words))
