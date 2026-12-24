#Q14.
#Create a class Battery with capacity.
#Create a class Mobile that contains a Battery object.
#Display mobile and battery details.



class Battery:
    def __init__(self, capacity):
        self.capacity = capacity


class Mobile:
    def __init__(self, brand, battery):
        self.brand = brand
        self.battery = battery

    def display(self):
        print("Mobile Brand:", self.brand)
        print("Battery Capacity:", self.battery.capacity)


b1 = Battery("5000 mAh")
m1 = Mobile("Redmi power 9", b1)

m1.display()

