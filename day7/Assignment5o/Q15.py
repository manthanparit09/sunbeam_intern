#Q15.Use filter()to extract positive numbers from a list.


def positive_num():
     list1=[1,2,-3,4,5,-6,7,8,-99,-55]
     positive_num_no = lambda n : n > 0 
    # filter
     positive_num_no_list = list(filter(positive_num_no,list1))
       
     print(f"list1 = {list1}")
     print(f"greater_than_50_no. list = {positive_num_no_list }")
    
positive_num()




