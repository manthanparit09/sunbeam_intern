#Q4.Create a class Circle with radius.
#Add a method to calculate the area.


class circle:
    def __init__(self,radius:float):
        self.rad=radius
    def Area_circle(self):
        print(f"The radius of circle: {self.rad}")
        return 3.14*self.rad*self.rad
a1=circle(10)
print("The Area of circle: ",a1.Area_circle())