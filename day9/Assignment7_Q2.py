#Q2.
#Given a list of integers, use map() to create a new list containing the cube of each number.



def square_num():
 numbers = [1,2,3,4,5,6,7,8,9,10]
 cube = lambda n : n ** 3
 cube_list = list(map(cube,numbers))
 print(f"list1 = {numbers}")
 print(f"cube_list = {cube_list}")
square_num()
