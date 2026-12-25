#Q15.
#Given a list of numbers, use filter() to extract negative numbers.

def neg_num():
     list1=[1,2,3,4,5,6,-7,8,9,-10,11]
     neg_no = lambda n : n < 0
    # filter
     neg_no_list = list(filter(neg_no,list1))
       
     print(f"list1 = {list1}")
     print(f"Negative no list = {neg_no_list}")
    
neg_num()

