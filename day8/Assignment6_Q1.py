#Q1.Create a class Person with attributes: name and age. Create an object and print its details.

class person:
    def __init__(self,Name:str,Age:int):
        self.Name=Name
        self.Age=Age
    def display_details(self):
        print(f"Name: {self.Name}")
        print(f"Age: {self.Age}")  
p1=person("Manthan",20)
p1.display_details()


