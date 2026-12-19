# find Longest Word
str=input('Enter a String :')
word=str.split()
long_word=""
for i in word:
    if len (i)> len(long_word):
        long_word=i
print("Longes word :",long_word)
print("Length:",len(long_word))