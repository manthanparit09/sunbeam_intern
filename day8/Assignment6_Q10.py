#Q10.Create a class Book with title and author.
#Add a method to display book details


class BOOK:
    def __init__(self,Book_name:str,Author:str):
        self.Name=Book_name
        self.Auth=Author
    def display_details(self):
        print(f"NAME OF BOOK: {self.Name}")
        print(f"THE AUTHOR NAME: {self.Auth}")  
p1=BOOK("Mahabharat","VED VYAS")
p1.display_details()