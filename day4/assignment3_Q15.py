#Q15. Write a function that takes a number and returns whether it is a palindrome.
def fun4():
    str = input("enter the string or number: ")

    if str == str[::-1]:
        print("Its a palindrome")
    else:
        print("Its NOT a palindrome")


fun4()