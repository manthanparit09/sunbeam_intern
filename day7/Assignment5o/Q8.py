#Q8.Use map()to add 5 to every element in a list.

def fun2():
    list1 = [11,22,33,44,55]

    # function for square of a number
    
    # def square(n):
     #   return n ** 2    

    # transformation function :
    add = lambda n : n +5

    add_list = list(map(add,list1))
    
    print(f"list1 = {list1}")
    print(f"add_list = {add_list}")


fun2()