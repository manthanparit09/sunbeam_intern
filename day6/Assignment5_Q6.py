#6.Create a set of even numbers from 1 to 20 using a loop.


def even_number():
   num={1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20}
   print("The 1 to 20 numbers: ",num)
   even=set()
   for i in num:
      if i %2 == 0:
       even.add(i)
   print("The set of even numbers in set of 1 to 20: ",even)
even_number()    