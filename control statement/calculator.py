print("--Menu Driven Program =---")
print("\nMenu")
while(True):
    print("\n1.Addition \n2.Substraction\n3.Multiplication\n4.Division \n5.Exit")
    ch=int(input('Enter Your Choice :'))
    num1=int(input('Enter First Number :'))
    num2=int(input('Enter Second Number :'))
    if ch==1:
        print('Addition is :',num1+num2)
    elif ch==2:
         print('Substraction is :',num1-num2)
    elif ch==3:
        print('Multiplicatoion is :',num1*num2)
    elif ch==4:
        print('Division is :',num1// num2)
    elif ch==5:
      print("Thank You ")
      break
    else:
        print("Invalid Choice ")