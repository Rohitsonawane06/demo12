#WPP to find profit or loss based on cosy price and selling price
cost_price=float(input('Enter a Cost Price :'))
selling_price=float(input('Enter a Selling Price :'))
if selling_price> cost_price:
    print(f"profit :{selling_price-cost_price}")
else:
    print(f"loss :{cost_price-selling_price}")