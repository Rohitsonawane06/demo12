# Exercise 4: Vehicle Insurance Premium Calculator
# Scenario: An insurance company calculates a sample annual premium based on the vehicle type and age of the
# vehicle.
# Requirements:
# • Accept vehicle type (Bike or Car) and vehicle age in completed years.
# • For a Bike: below 5 years → ■2,000; 5 years or more → ■3,000.
# • For a Car: below 5 years → ■5,000; 5 years or more → ■8,000.
# • Display vehicle type, vehicle age and applicable annual premium.
# • If the vehicle type is neither Bike nor Car, display an invalid vehicle type message.
# • If vehicle age is negative, display an invalid age message.

vechile=input('Enter Vehivle Bike OR Car :')
year=int(input('Enter Year :'))
if year<0 :
        print("Please Enter Postive age")
elif vechile=="Bike":
    if year<5:
        premimum=2000
    else:
        premimum=3000
        
    print("Vehicle Type",vechile)
    print("Vehicle Year",year)
    print("Premimum ",premimum)

elif vechile=="Car":
    if year <5:
        premimum=5000
    else:
        premimum=8000
    print("Vehicle Type",vechile)
    print("VEhicle Year",year)
    print("Premimum ",premimum)

else:
    print("Invalid Vehicle..")
    