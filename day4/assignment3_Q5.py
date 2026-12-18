#Q5. Write a function that takes three numbers and returns the largest number


def fun(n1,n2,n3):
      if n1 > n2 and n1>n3:
            return(n1)
      elif n2 >n1 and n2> n3:
            return(n2)
      else:
            return(n3)
n1=int(input("enter the first number: "))
n2=int(input("enter the second number: "))
n3=int(input("enter the third number: "))
res=fun(n1,n2,n3)
print("result ",res)