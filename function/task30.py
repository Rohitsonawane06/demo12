# 30. Write a function to display largest among three numbers.
def largest(num1,num2,num3):
    if num1>num2 and num1>num3:
        print('The Largest Number is:',num1)
    elif num2>num1 and num2 >num1:
        print('The Largest Number is  :',num2)
    else:
        print('The Largest Number is',num3)

largest(10,2,12)