tup=(10,20,30,40,50)
# task 1 : Access first and last element
print(tup[0],tup[4])
# task 2 : Count the occurrences of element 
tup1=(10,20,30,10,40,50,10)
frq={}
for i in tup1:
    if i in frq:
        frq[i]=1
    else:
        frq[i]=1
print(frq)

# task 3: Find the length  of the tuple
print('Length of the tuple is :',len(tup1))

# task4 :convert tuple to list and add element
tup1=(10,20,30,40,50)
list1=list(tup1)
list1.append(60)
print(list1)

# task 5 : Find max and min values
print('The Maximum value ',max(tup1))
print('The max value is  :',min(tup1))

# task 6 : Find sum of elements

print("Sum of tuple :",sum(tup1))

# task 7: Check if element exists
my_tuple=(10,20,30,40,50)
target=int(input('Enter the exists value :'))
if target in my_tuple:
    print(f"{target} exists in the tuple")
else:
    print(f"{target}is not exista in the tuple")

# task 8 : Perform tuple unpacking
num=(10,20,30,40,50,60)
a,b,*c=num
print(a)
print(b)
print(c)

# task 9 : Work with nested tuple and print element
my_tuple1=(10,20,30,40,(50,60,70),80,90)
for i in my_tuple1:
    print("Element  in tuple :",i)