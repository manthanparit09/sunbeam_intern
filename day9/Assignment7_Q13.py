#Q13.
#Given a list of numbers, use filter() to extract numbers greater than 50.



def even_num():
     list1=[1,2,3,4,5,6,7,8,9,10,11]
     greater_than_50 = lambda n : n >50
    # filter
     greater_no_list = list(filter(greater_than_50,list1))
       
     print(f"list1 = {list1}")
     print(f" The number greater than 50 no. list = {greater_no_list}")
    
even_num()
