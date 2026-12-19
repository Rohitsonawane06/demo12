#WPP  to Determine Whether a triangle is valid using angles
a1=int(input('Enter First Angle :'))
a2=int(input('Enter a Second Angle :'))
a3=int(input('Enter Third Angle :'))
if a1+a2+a3==180:
    print('Valid Triangle')
else:
    print('Invalid Triangle')