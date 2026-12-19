#  Word Frqency 
str=input('Enter a Sentence :')
word=str.lower().split()
word_count={}
for i in word:
    word_count[i]=word_count.get(i,0)+1
for i,count in word_count.items():
    print(f"{i}={count}")