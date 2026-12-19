# Task 7: Filter names by length
# Use filter() to keep names containing more than 5 characters.
# Input: names = ["Amit", "Priya", "Sanjay", "Neha", "Rohit", "Anushka"]
# Expected output: ["Sanjay", "Anushka"]

names = ["Amit", "Priya", "Sanjay", "Neha", "Rohit", "Anushka"]
final_name=lambda x:len(x)>5
print(list(filter(final_name,names)))