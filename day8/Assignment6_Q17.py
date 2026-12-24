#Q17.
#Create a class Item with name and price.
#Create a class Cart that contains multiple items.
#Add a method to calculate total price.



class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Cart:
    def __init__(self, items):
        self.items = items

    def total_price(self):
        total = 0

        for item in self.items:
            total = total + item.price

        return total


i1 = Item("Pen", 10)
i2 = Item("Book", 50)
i3 = Item("Bag", 500)
i4 = Item("pencil",5)
items = [i1, i2, i3,i4]

c1 = Cart(items)

print("Total Price:", c1.total_price())