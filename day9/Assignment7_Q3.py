#Q3.
#Given a list of temperatures in Celsius, use map() to convert them into Fahrenheit.
#Formula: F = (C × 9/5) + 32




def temp_convert():
 temp = [1,2,3,4,5,6,7,8,9,37]
 far = lambda c : (c*9/5)+32
 far_list = list(map(far,temp))
 print(f"Temperature in degree celsius= {temp} degree celsius")
 print(f"Temperature in fahrehenite= {far_list} fahrehenite")
temp_convert()