#Q13.Use filter()to extract numbers greater than 50 from a list.


def greater_num():
     list1=[1,2,3,4,5,6,7,8,99,55]
     greater_than_50_no = lambda n : n > 50 
    # filter
     greater_than_50_no_list = list(filter(greater_than_50_no,list1))
       
     print(f"list1 = {list1}")
     print(f"greater_than_50_no. list = {greater_than_50_no_list }")
    
greater_num()