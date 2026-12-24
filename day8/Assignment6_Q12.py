#Q12.Create a class Author with name.Create a class Book that has an Author object.
#Display book and author details.

class Author:
    def __init__(self,name:str):
        self._name = name
        


    def print_Author_details(self):
        print(f"Author Name = {self._name}")


class Book:
    def __init__(self,book:str,c1:Author):
        self._book = book
        self._name = c1

    def print_book_Details(self):
        print(f"THE BOOK NAME: {self._book}")
        self._name.print_Author_details()



Author1 = Author("VED VYAS")



p1 = Book("MAHABHARAT",Author1)
p1.print_book_Details()