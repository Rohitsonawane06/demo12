# Exercise 1: E-Commerce Delivery Charges
# Scenario: An online shopping company calculates delivery charges based on the customer's order amount. The
# checkout page must show the delivery fee and the final amount payable.
# Requirements:
# • Accept the order amount from the customer.
# • If the order amount is above ■2,000, delivery is free.
# • If the order amount is from ■1,000 to ■2,000 (inclusive), charge ■50 for delivery.
# • If the order amount is below ■1,000, charge ■100 for delivery.
# • Calculate and display the delivery charge and final payable amount.
# • If the entered order amount is zero or negative, display an invalid amount message.

amount=int(input('Enter a Amount :'))
if amount>=2000:
    delivery=0
    print("Free Delivery")
elif amount>=1000 and amount<2000:
    delivery=50
    print("50 RS For Delivery Charge")
elif amount>=100 and amount<1000:
    delivery=100
    print("100 Rs charge for Delivery charge")
else:
    print("Invalid Amount")

if amount>0:
    toal=amount+delivery
    print("Order Amount",amount)
    print("Delivery Charge ",delivery)
    print("Final Amount",toal)