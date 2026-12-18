#Q6. Write a function that takes a number and returns:
#"Positive"
# if the number is positive
#"Negative"
 #if the number is negative
#"Zero"
 #if the number is zero


def fun(num):
    if num > 0:
        return "positive"
    elif num<0:
        return "negative"
    else:
        return "zero"

num=int(input("enter the number: "))

res=fun(num)
print("the",num,"is",res)    