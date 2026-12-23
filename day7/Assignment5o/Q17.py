#Q17.Given a list of numbers, use filter()to keep only multiples of 5




def multiples_num():
     list1=[1,2,3,4,5,6,7,8,9,10,11]
     multiples_of_5 = lambda n : n % 5 == 0
    # filter
     multiples_of_5_list = list(filter(multiples_of_5 ,list1))
       
     print(f"list1 = {list1}")
     print(f"The list of numbers that are multiples of 5= {multiples_of_5_list}")
    
multiples_num()