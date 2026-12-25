#Q14.
#Given a list of numbers, use filter() to extract numbers divisible by 3.




def div_num():
     list1=[1,2,3,4,5,6,7,8,9,10,11]
     div_no = lambda n : n % 3 == 0
    # filter
     div_no_list = list(filter(div_no,list1))
       
     print(f"list1 = {list1}")
     print(f"The number divided by 3. list = {div_no_list}")
    
div_num()
