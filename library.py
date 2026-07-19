from member import Member
from book import Book

class Library:
    library_name = ' GM\'s Library'    #class variable
    
    def __init__(self, branch, location, books, members):
        self.branch = branch
        self.location = location
        self.books = books  #list of book objects
        self.members = members  #list of book objects
        

    def add_book(self, new_book):   #object 'new_book' is received
        for book in self.books: 
            if new_book.book_id == book.book_id:    #checks if book id matches with the existing books
                print('Book is already present')
                return False
        else:
            #after validating book id
            self.books.append(new_book) #add it to the list
            print(f'{new_book.name} added successfully')
            return True
        
    def save_books(self):     #saves books in books.txt
        with open('books.csv', 'w') as file:   #adding books
            for book in self.books:
                string = book.name + ',' + book.author + ',' + book.book_id + ',' + str(book.available) + '\n'
                file.write(string)
                

    def load_books(self):   #load books in 'books' list after the program starts
        try:                 
            with open('books.csv', 'r') as file:
             for line in file:  #iteratin through each line in books.text
                 line = line.strip()   #removes newline and extra spaces
                 parts = line.split(',')    #splits the line and saves each comma separated part in 'parts' array
                 if parts[3] == "True":
                     parts[3] = True
                 else:
                     parts[3] = False
                 new_book = Book(parts[0], parts[1], parts[2], parts[3])    #creating book object
                 self.add_book(new_book) #adding boook the 'books' list
        except FileNotFoundError:
            print('books.csv is not found.')

    def add_member(self, new_member):   #object 'member' is received
        if self.find_member(new_member.member_id):  # validate by id if new member is in the list
            print('Member is already present.')
            return False
        else:
            self.members.append(new_member) #add it to the list
            print(f'{new_member.first} {new_member.last} added to the {self.library_name}')
            return True
        
    def save_members(self):
        with open('members.csv', 'w') as file:
            for member in self.members:
                string = member.first + ',' + member.last + ',' + member.member_id + '\n'
                file.write(string)
                
        
    def  load_members(self):
        try:
            with open('members.csv', 'r') as file:
                for line in file:
                    line = line.strip() #removes extra white spaces and newline
                    parts = line.split(',')     #separating values by comma
                    new_member = Member(parts[0], parts[1], parts[2], books_borrowed=[])    #creating a new object
                    self.add_member(new_member)
        except FileNotFoundError:
            print('members.csv is not found')

    def remove_book(self, book_id):
        for book in self.books:
            if book_id == book.book_id:
                self.books.remove(book)
                print(f'{book.name} removed successfully.')
                return True
        return False
            
        
    def remove_member(self, member_id):
        for member in self.members:
            if member_id == member.member_id:
                print(f'{member.first} {member.last} removed from {self.library_name} successfully.')
                self.members.remove(member)
                return True
        return False
                

    def display_all_books(self):
        for book in self.books: #loop through all books
            print(book) #print information about each book
            print('\n')

    def find_member(self, member_id):  #helper method to find and return the book from the 'books' list
        for member in self.members:
            if member_id == member.member_id:   #if member is in the list
                return member   
        return

    def display_all_members(self):
        for member in self.members: #loops through 'members' list
            member.display_member_info() #prints in information about each member
            print('\n')

    def search_book(self, book_id):
        for book in self.books:
            if book_id == book.book_id:
                print(f'Book found in {self.library_name}.')
                print('Book\'s details:')
                print(book)
                return 
            
        print(f'Sorry! {book_id} is not in the {self.library_name}.')
        return  


    def borrow_book(self, book_id, member):
        if len(member.books_borrowed) < 3:
            for book in self.books:
                    if book_id == book.book_id:
                        if book.available:  #true
                            member.books_borrowed.append(book)
                            book.available = False
                            print(f"Book borrowed succesfully from {self.library_name}.")
                            return True
                        else:
                            print('Book found but already borowed.')
                            return False
            print(f'sorry, the book with id {book_id} not found{self.library_name}.')
            return False
        else:
            print(f'Borrow limit for {member.member_id} is full.')
            return False
            
    def return_book(self, book_id, member):
        for book in self.books:
            if book_id == book.book_id:
                if not book.available:  #false
                    if book in member.books_borrowed:
                        member.books_borrowed.remove(book)
                        book.available = True
                        print(f"Book returned succesfully to{self.library_name}.")
                        return True
        print(f'sorry, failed to return the book with id {book_id}.')
        return False