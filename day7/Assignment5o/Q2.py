#list to be used in the question
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

#Q2.Use map() to convert a list of integers into a list of strings.

def convert():

   numbers=[1,2,3,4,5,6,7,8,9,10]
   str_list=[]
   for n in numbers:
    str_list.append(str(n))
   print("Numbers: ",numbers)
   print("using loop: ",str_list)

convert()
#-------
def convert2():
   numbers=[1,2,3,4,5,6,7,8,9,10]
   result=list(map(str,numbers))
   print("The String List: ",result)
convert2()