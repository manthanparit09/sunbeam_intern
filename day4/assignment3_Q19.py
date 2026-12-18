#Q19. Write a function that takes a string and returns whether it is a palindrome

def fun4():
    str = input("enter the string or number: ")

    if str == str[::-1]:
        return"Its a palindrome"
    else:
        return"Its NOT a palindrome"


print(fun4())