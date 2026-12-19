# Count Vowels,Consonant ,Digits and space 
str=input('Enter a String :')
vowels=0
consonant=0
digit=0
space=0
for i in str.lower():
    if ( i in ['a','e','i','o','u']):
        vowels+=1
    elif (i.isalpha()):
        consonant+=1
    elif (i.isdigit()):
        digit+=1
    else:
        space+=1
print('Vowels',vowels)
print('Consonant',consonant)
print('Digit',digit)
print('Space',space)

