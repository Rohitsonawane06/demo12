# Check Anagram
str1=input('Enter First String ;')
str2=input('Enter a Second String :')
if sorted(str1)==sorted(str2):
    print('the string are anagrams')
else:
    print('the String are not anagram')