#7.Create a set containing the squares of numbers from 1 to 10.
def square_num():
 num={1,2,3,4,5,6,7,8,9,10}
 print("the numbers : ",num)
 squares=set()
 for i in num:
   squares=i*i
   
   print("square of ",i,"number:",squares)

square_num()

