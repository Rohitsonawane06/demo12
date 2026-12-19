# Extract Email addresses
text=input('Enter Sentence :')
elist=text.split()
for i in elist:
    if '.com' in i and '@'in i:
        print('Emial Id is :',i)