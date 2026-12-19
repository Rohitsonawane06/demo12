# Word Frequency Counter( Count occurrences of ech word in a sentence)
sentence='i am Rohit Sonawane form mca student and good driving skill '
word=sentence.lower().split()
count={}
for i in word:
    if i in count:
        count[i]+=1
    else:
        count[i]=1
print("Count occurrences of ech word:",count)