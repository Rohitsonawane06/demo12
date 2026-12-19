'''# ATM Case Study 
1.Create Account
2.Deopsite
3.withdraw 
4.check Balance
'''

print("---ATM --")
Balance=10000

print("\nMenu\n1.Create Account Your Account")

name=input('Enter Name :')
mobile=int(input('Enter Mobile Number :'))
pin=int(input('Enter Pin:'))
print("Account Successfull Created \nName",name,"\nmobile no",mobile,"\nPin",pin)
print("\n1.Deposite Amount\n2.Withdraw amount\n3.check Balance")
choice=int(input('Enter Your Choice:'))
if choice==1:
    pas=int(input('Enter Your Pin:'))
    if pas==pin:
        amount=int(input('Enter Your Depsoite  Amount :'))
        Balance+=amount
        print(f"Your {amount} Successfully Deposite",Balance)
elif choice ==2:
    pas=int(input('Enter Your Pin:'))
    if pas==pin:
        amount=int(input('Enter Withdraw Amount :'))
        if amount>Balance:
            print("unsfficent Balance...")
        elif amount>0:
            Balance-=amount
            print(f"Your {amount} Successfully withdraw",Balance)
        else:
            print("Please Enter Valid Valid Amount ")
elif choice==3:
    pas=int(input('Enter Your Pin:'))
    if pas==pin:
        print(f"Your Available Balance is {Balance}")






     