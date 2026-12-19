# 27. Write a function to find factorial.
def factorial(num):
    fact=1
    for i in range(1,num+1):
        fact=fact*i
    print("Factorial is :",fact)
factorial(5)