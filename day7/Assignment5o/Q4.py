#list to be used in the question
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


#Q4.Given a list of temperatures in Celsius, use map() to convert them to Fahrenheit.
#Formula: F = (C × 9/5) + 32

def temperature():
    temp=[1,2,3,4,5,6,7,8,9,10]
    far= lambda c:(c*9/5)+32
    temp_list=list(map(far,temp))
    print("The temperature in celcius: ",temp)
    print("The Temperature in fahrenheit: ",temp_list)
temperature()