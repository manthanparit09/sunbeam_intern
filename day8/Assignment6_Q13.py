#Q13.
#Create a class 
#Address
 #with city and state.
#Create a class 
#Person
# that has an 
#Address
# object.
#Display person and address details

class Address:
    def __init__(self, city, state):
        self.city = city
        self.state = state


class Person:
    def __init__(self, name, address):
        self.name = name
        self.address = address

    def display(self):
        print("Name:", self.name)
        print("City:", self.address.city)
        print("State:", self.address.state)


a1 = Address("Kolhapur", "Maharashtra")
p1 = Person("Manthan", a1)

p1.display()