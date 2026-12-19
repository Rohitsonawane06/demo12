# Write a function to find the product of all elements in a list.
def product():
    my_list=[1,2,3,4,5]
    product=1
    for i in my_list:
        product=product*i
    print('product of element:',product)

product()