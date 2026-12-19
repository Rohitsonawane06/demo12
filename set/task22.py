# Count Unqiue vowels in a sentence
sentence=input('Enter a Sentence :')
vowels='a','e','i','o','u'
found_vowels=set()
for char in sentence.lower():
    if char in vowels:
        found_vowels.add(char)

print("Unique vowels count",len(found_vowels))