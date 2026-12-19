# 7. Write a function that returns number of vowels in a string.
def vowels(name):
    count=0
    for i in name:
        if i in ['a','e','i','o']:
            count=count+1
    print("The Vowels count ",count)
vowels("Sonawane")