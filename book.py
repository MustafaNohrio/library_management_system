class Book:
    def __init__(self, name, author, book_id, available):
        self.name = name
        self.author = author
        self.book_id = book_id
        self.available = available
        
    
    def __str__(self):  #prints information about a book
        return f" Book: {self.name} \n Author: {self.author} \n Book Id: {self.book_id} \n Available: {self.available}"
