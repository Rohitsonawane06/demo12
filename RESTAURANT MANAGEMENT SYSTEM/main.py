# RESTAURANT MANAGEMENT SYSTEM
# Application Menu
# ========================================
# ABC RESTAURANT MANAGEMENT
# ========================================
# 1. Display Food Menu
# 2. Place Order
# 3. View Current Order
# 4. Remove Item from Order
# 5. Generate Final Bill
# 6. Make Payment
# 7. Exit
# ========================================
# Enter Your Choice:




def main():
    while True:
        print("=============================")
        print("Rs RESTAURANT MANAGEMENT")
        print("==============================")
        print("1.Display Food Menu")
        print("2.Place Order")
        print("3.View Current Order")
        print("4.Remove Item from Order")
        print("5.Generate Final Bill")
        print("6.Make Payment")
        print("7.Exit")
        print("==============================")
        ch = int(input(("Enter Your Choice:")))

        if ch==1:
            display_menu()
        elif ch==2:
            place_order()
        elif ch==3:
            view_order()
        elif ch==4:
            remove_order()
        elif ch==5:
            generate_bill()
        elif ch==6:
            make_payment()
        elif ch==7:
            print("Thank You For visit Again")
            break
        else:
            print("Invalid Choice..")

food_menu={
     1: {"name": "Pizza", "price": 250},
    2: {"name": "Burger", "price": 120},
    3: {"name": "Sandwich", "price": 100},
    4: {"name": "Pasta", "price": 180},
    5: {"name": "French Fries", "price": 90},
    6: {"name": "Cold Coffee", "price": 110},
    7: {"name": "Biryani", "price": 220}
}
order={}
def display_menu(): 
    for i in food_menu :
        print(i,food_menu[i]["name"],"Rs.",food_menu[i]["price"])

def place_order():
    display_menu()
    id=int(input('Enter Item id :'))
    if id in food_menu:
        quantity=int(input('Enter Quantity :'))
        if quantity>0:
            if id in order:
                 order[id]+=quantity
            else:
                order[id]=quantity
            print("Orderd Added Successfully")
        else:
            print("Quanitity Must Be Greater Than Zero..")

    else:
        print("Invalid Id")

def view_order():
    total=0
    if len(order)==0:
        print("Order is Empty")
    else:
        print("\n Your Order.")
        for i in order:
            amount=food_menu[i]["price"] * order[i]
            print(food_menu[i]["name"],"X",order[i],"=",amount)
            total+=amount
        print("SubTotal '",total)

def remove_order():
    id=int(input("Enter Order Id :"))
    if id in order:
        del order[id]
        print("Item Removed Successfully..")
    else:
        print("Item Not Found")

def generate_bill():
    if len(order)==0:
        print("Order Is Empty")
        return 0
    total=0
    print("\nFinal Bill")
    for i in order:
        amount=food_menu[i]["price"] * order[i]
        print(food_menu[i]["name"],"X",order[i],"=",amount)
        total+=amount
    gst=total*5/100
    grand_total=total+gst
    print("Subtotal",total)
    print("Adding Gst(5%)",gst)
    print("Final Bill",grand_total)

    return grand_total

def make_payment():
    if len(order)==0:
        print("Invalid Order")
        return
    total=generate_bill()
    print("1.Cash")
    print("UPI")
    print("3.Card")
    ch=int(input('Enter Your Choice:'))
    if ch==1:
        print("Payment Successfull - cash")
    elif ch==2:
        print("Payment Successfull - UPI")
    elif ch==3:
        print("Payment Successfull- Card")
    else:
        print("Invalid Payment ")
        return
    print("Total Amount",total)
    print("Thank You!   ")
    order.clear()

    

main()