#10.Create a tuple of 15 numbers and display only the even numbers.



num=(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15)
print("The all NUmbers: ",num)
even=set()
for i in num:
   if i%2==0:
      even.add(i)
print("The even numbers: ",even)



