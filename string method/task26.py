# Basic Email Validator
email=input('Enter a E-mail:')
add,domain=email.split('@')
if add == "":
    print("Email are Invalid")
elif domain =="":
    print('Email are Invalid')
elif ".com" not in domain:
    print('Email are Invalid')
else:
    print('Email are Valid')