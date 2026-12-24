#Q8.Create a class Temperature with a Celsius value.
#Add a method to convert it to Fahrenheit.


class Temperature:
    def __init__(self,celsius:float):
        self.cel=celsius
    #*9/5)+32
    def convert(self):
        print(f"The temperature in celsius: {self.cel}")
        return(self.cel*9/5)+32
t1=Temperature(37)
print("The temperature in Fahrenheite: ",t1.convert())

