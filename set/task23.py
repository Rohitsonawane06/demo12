# Find Common word between tow senetence
sent1='Rohit is the mca student'
sent2='Rohit is a driving clearly'
word1=set(sent1.lower().split())
word2=set(sent2.lower().split())
common=word1.intersection(word2)
print('The Common Word in both Sentence :',common)