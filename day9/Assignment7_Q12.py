#Q12.
#Given a list of integers, use filter() to extract all odd numbers.


def even_num():
     list1=[1,2,3,4,5,6,7,8,9,10,11]
     odd_no = lambda n : n % 2 != 0
    # filter
     odd_no_list = list(filter(odd_no,list1))
       
     print(f"list1 = {list1}")
     print(f"Odd no. list = {odd_no_list}")
    
even_num()
