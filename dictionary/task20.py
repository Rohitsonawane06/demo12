# Inventory Management ( Add,update ,Remove and  display products)
inventory={}

inventory["Apple"]='40kg'
inventory["Banana"]='30kg'
inventory["Grapes"]='45kg'

print("Add Products in Inventory :",inventory)

inventory["Apple"]='55kg'
print("Updated Product:",inventory)

inventory.pop('Banana')
print("Remove Product",inventory)