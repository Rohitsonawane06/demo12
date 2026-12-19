#WPP to check 
age=int(input('Enter Age :'))
Perc=int(input('Enter Percentage :'))
backlos=int(input('Enter How Many Backlog you :'))
if age>21 and age>30:
    if Perc>60:
        if backlos<=0:
            print('You are Eligible ')
    else: 
        print('YOur are not Elgible your Percentage is less')
else:
    print('ypur are not Eligible you are under age')