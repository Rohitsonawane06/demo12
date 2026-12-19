# Invert Dictionary( Swap keys and values of a dictionary)
data={'name':'John','Age':20,'City':'Mumbai'}
new={value:key for key,value in data.items()}
print("Swap keys and values",new)