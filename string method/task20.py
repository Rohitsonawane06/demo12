# First Non -Repeating Character 
str=input('Enter String :')
for ch in str:
    if str.count(ch)==1:
        print('first non-repeating character :',ch)
        break
else:
    print('no non-repeating character found')