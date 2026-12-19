word=input('Enter a String :')
current_no=" "
print("Number Found")
for char in word + " ":
    if char.isdigit():
        current_no+=char
    elif current_no:
        print(current_no)
        current_no= ""