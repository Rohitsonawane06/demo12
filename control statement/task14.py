# WPP to check whether a character is uppercase ,lowercase digit or special symbol
character=input('Enter a Character :')
if character.isupper():
    print(f"{character}Uper case ")
elif character.islower():
    print(f"{character} Lower Case")
elif character.isdigit():
    print(f"{character}is Digit")
else:
    print(f"{character} is Symbol")