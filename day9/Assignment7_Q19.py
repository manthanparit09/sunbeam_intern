#Q19.
#From a list of numbers, use filter() to select numbers greater than 10, then use map() to double them


def greater_num():
     list1=[1,2,3,4,5,6,7,8,99,55]
     greater_than_10_no = lambda n : n > 10
    # filter
     greater_than_10_no_list = list(filter(greater_than_10_no,list1))
     double=lambda  greater_than_10_no: greater_than_10_no*2
     double_list=list(map(double,greater_than_10_no_list))
       
     print(f"list1 = {list1}")
     print(f"greater_than_10_no. list = {greater_than_10_no_list }")
     print("The Double of number greater than 10: ",double_list)
    
greater_num()