# Find Shortest Word

str=input('Enter a String :')
word=str.split()
sort_word=word[0]
for i in word:
    if len (i)< len(sort_word):
        long_word=i
print("sorted word :",sort_word)
print("Length:",len(sort_word))