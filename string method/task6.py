#Count a Specific Character
str=input('Enter a String :')
char=input('Enter a Character:')
count=str.count(char)
print(f"character {char} occurs{count} time ")
count=0
for i in str:
    if i== char:
        count+=1
print(f"character {char} occurs{count} time  using loop")