#Create a Book class. Its constructor should accept book ID, title, and available copies.
from datetime import date

class Book:

    def __init__(self,book_ID,Title,Available_copies):
        self.book_ID=book_ID
        self.Title=Title
        self.Available_copies=Available_copies
        self.date=date.today()

#Create a Book object and call its display() method to print its details.
    def display(self):
        print("Book Id is", self.book_ID)
        print("Title is :",self.Title)
        print("Available Copies are:", self.Available_copies)
        print("Date of issue",self.date)

#Store the copy count in self.__copies. Write get_copies() to read it and set_copies() to update it.
    def get_copies(self):
        return self.__copies

    def set_copies(self,copies):
        self.__copies=copies

    

bk1 = Book(21221,"King of Greed",4)
bk1.display()
bk1.set_copies(7)
print("Available copies are :",bk1.get_copies())

