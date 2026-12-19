'''''
1]Arithmetic oprator 
Task 1 : Basic calculator
'''
'''n1=int(input('Enter the First Number:'))
n2=int(input('Enter the Second number:'))

print('Addition=',n1+n2)
print('Substraction',n1-n2)
print('Multiplication',n1*n2)
print('Division',n1 /n2)
print('power',n1**2)
print('Module',n1%n2)
print('floor division',n1//n2)

# Task 2 Square and cube
num=int(input('Enter a number:'))
print('Square',num**2)
print('Cube',num**3)

# Task 3 Even or odd
num=int(input('Enter a number :'))
print(f"{num} is {'Even 'if num%2==0 else 'odd'}")

# task 4  Student Marks calculator find marks and avg
num_of_subject=int(input('Enter a marks of subject:')) 
marks=[]
for i in range (num_of_subject):
    subject=int(input(f"Enter a five subject score {i+1}:"))
    marks.append(subject)
print(subject )
total_marks=sum(marks)
avg_marks=total_marks/num_of_subject
print(avg_marks)
print(total_marks)

# task 5  time conversion
seconds=int(input("Enter a seconds"))
hours= seconds //3600
minutes= (seconds % 3600)//60
remaing_second=seconds % 60
print("Hours",hours)
print("Minutes",minutes)
print("Seconds",remaing_second)

#  task 6 equal or different 
num1=int(input('Enter a first number :'))
num2= int (input('Enter a second number :'))
print("are equsal",num1==num2)
print(" are different ",num1!=num2) 

# Task 7 Voting age check
age=int(input('Enter a age :'))
if age>=18:
    print("Eligible to vote",age)
else:
    print("Are not Eligible")

# task 8 Greater Number
num1=int(input('Enter a  first number:'))
num2=int(input('Enter a second number :'))
if num1>num2:
    print("Greater number :",num1)
elif num2>num1:
    print("Greater number :",num2)

# task 9  Passing Marks

num=int(input("Enter a marks :"))
if num>=35:
    print("Passed",num)
else :
    print("Faild ")

# Task 10 Budget Check
num=int(input('Enter a Budget :'))

print("Within Budget ",num<=1000)'''

# Task 11 Number Range Checker
