#Q11.
#Given a list of integers, use filter() to extract all even numbers.


def even_num():
     list1=[1,2,3,4,5,6,7,8,9,10,11]
     even_no = lambda n : n % 2 == 0
    # filter
     even_no_list = list(filter(even_no,list1))
       
     print(f"list1 = {list1}")
     print(f"Even no. list = {even_no_list}")
    
even_num()


