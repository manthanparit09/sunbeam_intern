#Q18. Write a function that takes a string and returns the count of vowels in the string

def count_vowel(text):
    vowels = ['a','e','i','o','u','A','E','I','O','U']
    count=0
    for c in text:
        if c in vowels:
            count=count+1
    return count
word=str(input("enter the string: "))  
print(count_vowel(word))