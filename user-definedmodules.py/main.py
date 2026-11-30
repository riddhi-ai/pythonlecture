# # from .status import stock_status

# from status import stock_status

# class Book:
#     def __init__(self,book_ID,Title,copies):
#         self.book_ID=book_ID
#         self.Title=Title
#         self.copies=copies

#     def display(self):
#         print("Book Id is ", self.book_ID)
#         print("Title of Book is ", self.Title)
#         print("Copies of Book", self.copies)

# bk1=Book(101,"King of greed",4)
# bk2=Book(102,"Chasing Hope",0)
# bk2.display()
# print("Stock:",stock_status(bk2.copies))

from status import stock_status
class Book:
    def __init__(self,Book_ID,Title,copies):
        self.Book_ID=Book_ID
        self.Title=Title
        self.copies=copies
        
    def display(self):
        print("Book ID", self.Book_ID)
        print("Title",self.Title)
        print("copies",self.copies)


bk1=Book(101,"King of Greed",2)
bk2=Book(102,"Hope",0)
bk1.display()
bk2.display()
print("Available stock :", stock_status(bk2.copies))
