# Character Frequency
str=input('Enter a String :')
frequency={}
for char in str :
    if char in frequency:
        frequency[char]+=1
    else:
        frequency[char]=1
for char,count in frequency.items():
    print(f"{char}={count}")