#Q9. Write a function that takes age as input and returns whether the person is eligible to vote.


def func(age):
    if age>=18:
        return "The person Eligible for voting"
    else:
        return "The person is not Eligible for voting"

age=int(input("enter the age of person: "))

print(func(age))
    