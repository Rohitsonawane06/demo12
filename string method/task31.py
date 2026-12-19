word=input('Enter a String :')
my_list=word.split()
vowels=['a','e','i','o','u']
count=0
for word in my_list:
    count1=0
    for i in word:
        if i.lower() in word:
            count1+=1
    if count<count1:
        count= count1
        word1=word
print(word1) 
print(count)