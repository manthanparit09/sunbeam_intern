#list to be used in the question
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


#Q3.Use map()to multiply each element of a list by 10.



def multiply_num():
 numbers = [1,2,3,4,5,6,7,8,9,10]
 mul = lambda n : n * 10
 mul_list = list(map(mul,numbers))
 print(f"list1 = {numbers}")
 print(f"The numbers after multiply by 10 = {mul_list}")
multiply_num()