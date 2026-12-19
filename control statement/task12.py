#WPP to find the largest of three number using if-else
num1=int (input('Enter First numbers :'))
num2=int(input('Enter a second number :'))
num3=int(input('Enter a thirst number :'))
if num1>num2 and num1>num3:
    print(f"{num1} is largest")
elif num2>num1 and num2 >num3:
    print(f"{num2}is largest")
elif num3>num1 and num3>num1:
    print(f"{num3} is largest")