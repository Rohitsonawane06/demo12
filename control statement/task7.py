#WPP to check wheether the last digit of a given number is 5 or not
num=int(input('Enter a Number :'))
list=[int(d) for d in str(num)]
if list[-1]==5:
    print("Last digit is 5")
else:
    print('Ths last digit are not 5')