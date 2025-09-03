def total_price(price,quantity=1,tax_rate=0.05):
    total = price*quantity
    tax = total*tax_rate
    return total+tax
print("Total default quantity and tax:", total_price(200))
print("Total custom quantity and default tax:",total_price(300, 2))
print("Total all values provided: ", total_price(400, 3,0.09))
