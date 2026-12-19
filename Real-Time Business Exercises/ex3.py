# Exercise 3: Hospital Patient Temperature Category
# Scenario: A hospital reception system records a patient's body temperature and displays a basic temperature
# category for staff reference.
# Requirements:
# • Accept the patient's body temperature in Celsius.
# • Below 35°C: Low temperature.
# • From 35°C to 37.5°C (inclusive): Normal range.
# • Above 37.5°C and up to 38.5°C (inclusive): Mild fever range.
# • Above 38.5°C: High fever range.
# • For this exercise, treat values below 25°C or above 45°C as invalid input.

temp=int(input('Enter a Temperature:'))
if temp<25  or temp>45:
    print("Invalid Temperature")
elif temp<35:
    print("low Temperature")
elif temp<35 or temp >37:
    print("Normal Temperature")
elif temp >38:
    print("Fever Temperature")
elif temp <25 or temp>45:
    print("Invalid Input")