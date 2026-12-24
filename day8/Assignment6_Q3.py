#Q3.Create a class Rectangle with length and width.
#Add a method to calculate and return the area.


class rectangle:
    def __init__(self,length:float,width:float):
        self.len=length
        self.bredth=width
    def Area_rectangle(self):
        return self.len*self.bredth
a1=rectangle(10,20)
print("The Area of rectangle: ",a1.Area_rectangle())