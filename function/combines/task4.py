# Task 20: Process employee salaries
# First filter employees whose salary is at least 30,000. Then use map() to increase each selected salary by 10%.
# Finally, use reduce() to calculate the total of the updated salaries. Work with the salary values only.
# Input: employees = [{"name": "Asha", "salary": 28000}, {"name": "Vijay", "salary":
# 35000}, {"name": "Meera", "salary": 42000}, {"name": "Karan", "salary": 25000}]
# Expected output: 84700.0
from functools import reduce
employees = [{"name": "Asha", "salary": 28000}, {"name": "Vijay", "salary":
35000}, {"name": "Meera", "salary": 42000}, {"name": "Karan", "salary": 25000}]
filter_emp=lambda x :x['salary']>=35000
map_emp=lambda x:x['salary']*0.10+x['salary']
reduce_emp=lambda x,y:x+y
print(reduce(reduce_emp,list(map(map_emp,list(filter(filter_emp,employees))))))