# Write a function to count words in a sentence.
def count_word(word):
    sentence=word.split()
    print('Total  Word:',len(sentence))


count_word("Python is easy  to learn")