
#Q11.Create a class Engine with attribute power.Create a class Car that has an Engine object.
#Display car and engine details




class Car:
    def __init__(self,model,company):
        self._model = model
        self._company = company


    def print_car_details(self):
        print(f"Car Model = {self._model}, Company = {self._company}")


class Engine:
    def __init__(self,power:int,c1:Car):
        self._pow = power
        self._car = c1

    def print_person_Details(self):
        print(f"power in watt: {self._pow}")
        self._car.print_car_details()



car1 = Car("Scorpio","Mahindra")

# car1.print_car_details()

p1 = Engine(300,car1)
p1.print_person_Details()