# Find all unique character in string
sent='programming'
unique=[]
for  char in sent:
    if char not in unique:
        unique.append(char)
       
print("uniquw word:",unique)