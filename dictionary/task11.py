# Count Frequency of number in a list using a dictionary
data=[10,20,30,10,20,40,20,30,40]
frequnt={}
for num in data:
    if num in frequnt:
        frequnt[num]+=1
    else:
        frequnt[num]=1
print("Frequency of number:",frequnt)