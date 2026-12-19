# Remove Duplicate Character
str=input('Enter a String:')
result=""
for ch in str:
    if ch not in result:
        result=result+ch
print('after removing duplicates:',result)