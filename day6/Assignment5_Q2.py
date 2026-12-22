#2. Product Inventory 
#• Create a dictionary containing product names and quantities. 
#• Allow the user to purchase products. 
#• Reduce the available quantity. 
#• Display products that are out of stock.




def purchase(products, name, quantity):
    if name in products:
        if products[name] >= quantity:
            products[name] -= quantity
            print("Purchase successful")
        else:
            print("Not enough stock")
    else:
        print("Product not found")


def out_of_stock(products):
    print("Out of Stock Products:")
    for name, qty in products.items():
        if qty == 0:
            print(name)


products = {
    "Pen": 10,
    "Book": 5,
    "Pencil": 0
}

purchase(products, "Pen", 2)

print("Available Products:", products)

out_of_stock(products)
