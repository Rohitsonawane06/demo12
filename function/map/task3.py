# Task 11: Add tax to prices
# Use map() to add 18% tax to each product price. Round the result to 2 decimal places.
# Input: prices = [100, 250, 499, 1200]
# Expected output: [118.0, 295.0, 588.82, 1416.0]

# prices = [100, 250, 499, 1200]
prices = [500]
price=lambda x :  x*0.18+x
print(list(map(price,prices)))



