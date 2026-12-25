#Q1.
#Given a list of integers, use map() to create a new list containing the square of each number.




def square_num():
 numbers = [1,2,3,4,5,6,7,8,9,10]
 sqr = lambda n : n ** 2
 sqr_list = list(map(sqr,numbers))
 print(f"list1 = {numbers}")
 print(f"sqr_list = {sqr_list}")
square_num()



