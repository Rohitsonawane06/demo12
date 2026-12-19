# WPP to check calculate based on salary and year of servise
year=int(input('Enter Year of servise:'))
salary=int(input('Enter Salary :'))
bonus=0
if year>=10:
    bonus=salary *10/100
    print(f"Bonus :{bonus} Salary {salary+bonus}")
elif year>=5:
    bonus=salary *5/100
    print(f"Bonus :{bonus} Salary {salary+bonus}")
else:
    print(f"Bonus : No Bonus Salary {salary}")