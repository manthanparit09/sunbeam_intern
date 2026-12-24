#Q6.Create a class Calculator with methods:
#add(a, b)
#subtract(a, b)
#multiply(a, b)
#divide(a, b)

class calculator:

    def __init__(self,a:float,b:float):
        self.int1=a
        self.int2=b
    def Add_func(self):
        print(f"The first integer:{self.int1} ")
        print(f"The second integer:{self.int2}")
        return self.int1+self.int2
    def sub_func(self):
            print(f"The first integer:{self.int1} ")
            print(f"The second integer:{self.int2}")
            return self.int1-self.int2
    def mul_func(self):
            print(f"The first integer:{self.int1} ")
            print(f"The second integer:{self.int2}")
            return self.int1*self.int2
    def div_func(self):
            print(f"The first integer:{self.int1} ")
            print(f"The second integer:{self.int2}")
            if self.int1 > self.int2:
             return self.int1/self.int2
            else:
                 return self.int2/self.int1
a1=calculator(12,6)          
print("The addition of two numbers: ",a1.Add_func())
print("The substraction of two numbers: ",a1.sub_func())
print("The multiplication of two numbers: ",a1.mul_func())
print("The division of two numbers: ",a1.div_func())