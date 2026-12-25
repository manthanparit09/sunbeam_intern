#Q18.
#From a list of integers, use filter() to select even numbers, then use map() to square them.


def even_num():
     list1=[1,2,3,4,5,6,7,8,9,10,11]
     even_no = lambda n : n % 2 == 0
    # filter
     even_no_list = list(filter(even_no,list1))
     sqr=lambda even_no:even_no**2
     square_of_even_no=list(map(sqr,even_no_list)) 
     print(f"list1 = {list1}")
     print(f"Even no. list = {even_no_list}")
     print("The square of even numbers: ",square_of_even_no)
    
even_num()