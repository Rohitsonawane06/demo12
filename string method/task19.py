# Find Duplicate Characters
str=input('Enter a String :')
str=str.replace(" ","")
print('Duplicate Character :')
for ch in str:
    if str.count(ch)>1:
        print(ch)