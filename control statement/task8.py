#WPP to accept a username and password .if both match predefined credentials,display  "login successful": otherwise display 
#invalid credentilas
username=input('Enter a username :')
password=int(input('Enter a Password :'))
if username=='admin' and password ==1234:
    print('Login Successful..')
else:
    print("Unceessful Loginad")