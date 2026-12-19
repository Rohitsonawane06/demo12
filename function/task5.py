#5. Write a function that returns factorial.
def factorial(num):
    result=1
    if num==0:
        return 0
    else:
        for i in range(1,num+1):
            result*=i
        print(result)
factorial(5)