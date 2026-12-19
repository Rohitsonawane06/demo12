# Task 19: Calculate total cart value
# A shopping cart contains product prices and quantities. Use map() to calculate
#  each item's amount (price × quantity),
# then use reduce() to calculate the grand total.
# Input: cart = [(100, 2), (250, 1), (80, 3), (500, 1)]
# Expected output: 1140

from functools import reduce
cart = [(100, 2), (250, 1), (80, 3), (500, 1)]
result_1=lambda x:x[0]*x[1]
result_2=lambda x,y:x+y
print(reduce(result_2,list(map(result_1,cart))))
