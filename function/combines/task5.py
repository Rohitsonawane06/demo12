# Task 21: Analyse student results
# Given the student dictionary, use filter() to select students who scored at least 60, map() 
# to extract their names, and
# reduce() to calculate the total marks of the selected students. Use lambda expressions.
# Input:
# students = [{"name": "Aarav", "marks": 78}, {"name": "Diya", "marks": 54}, {"name":
# "Kabir", "marks": 91}, {"name": "Isha", "marks": 60}, {"name": "Om", "marks": 42}]
# Expected outputs:
# Names: ["Aarav", "Kabir", "Isha"]
# Total marks: 229

from functools import reduce
students = [{"name": "Aarav", "marks": 78}, {"name": "Diya", "marks": 54}, {"name":
"Kabir", "marks": 91}, {"name": "Isha", "marks": 60}, {"name": "Om", "marks": 42}]
filter_stud=lambda x: x for x in students.values()>=60
print(list(filter(filter_stud,students)))