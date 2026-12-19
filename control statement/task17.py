#WPP to checkl whether a number is divisble by 2,3 both or more
num=int(input('Enter a Number :'))
if num%2==0:
    if num%3==0:
        print('Number is divisble by both')
    else:
        print('number is divisble by 2')
elif num%3==0:
    print('number is divisble by 3')
else:
    print('number is divisble by both')