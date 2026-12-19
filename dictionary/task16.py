# Character Frequency COunter(count frequency of each character in a string)
char='programming python '
frequnt={}
for num in char:
    if num in frequnt:
        frequnt[num]+=1
    else:
        frequnt[num]=1
print("Frequency of each character:",frequnt)