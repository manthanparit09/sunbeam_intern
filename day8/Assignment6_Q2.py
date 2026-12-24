#Q2.Create a class Car with attributes: brand and model.Add a method to display car details


class car:
    def __init__(self,brand:str,model:str):
        self.Name=brand
        self.mode=model
    def display_details(self):
        print(f"Brand name: {self.Name}")
        print(f"Model name: {self.mode}")  
p1=car("Tata","Nexon")
p1.display_details()