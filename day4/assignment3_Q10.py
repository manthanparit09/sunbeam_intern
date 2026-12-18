#Q10. Write a function that takes three sides of a triangle and returns whether the triangle 
# is valid.

def triangle(s1,s2,s3):
      if s1==s2==s3 :
            return "the this three sides of equilateral triangle"
      else:
            return"the this three sides of not equilateral triangle"

s1=int(input("Enter the side of triangle"))
s2=int(input("Enter the side of triangle"))
s3=int(input("Enter the side of triangle"))

print(triangle(s1,s2,s3))