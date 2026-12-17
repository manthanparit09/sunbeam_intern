#2] Write a Python Program to Convert Celsius To Fahrenheit vice versa. 
#fahrenheit = (celsius * 1.8) + 32

celsius = float(input("enter the temperature in celsius: "))
    
fahrenheit = (celsius * 1.8) + 32
print("Temperature in Farenheite is ",fahrenheit)

celsius=(fahrenheit-32)/1.8
print("Temperature in celsius is ",celsius)


