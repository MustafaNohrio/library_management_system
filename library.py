class Book:
    def __init__(self, name, author, book_id, available):
        self.name = name
        self.author = author
        self.book_id = book_id
        self.available = available
        
    
    def __str__(self):  #prints information about a book
        return f" Book: {self.name} \n Author: {self.author} \n Book Id: {self.book_id} \n Available: {self.available}"


class Library:
    library_name = ' GM Library'    #class variable
    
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
        with open('books.txt', 'w') as file:   #adding books
            for book in self.books:
                string = book.name + ',' + book.author + ',' + book.book_id + ',' + str(book.available) + '\n'
                file.write(string)
                

    def load_books(self):   #load books in 'books' list after the program starts
        try:                 
            with open('books.txt', 'r') as file:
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
            print('books.txt is not found.')

    def add_member(self, new_member):   #object 'member' is received
        if self.find_member(new_member.member_id):  # validate by id if new member is in the list
            print('Member is already present.')
            return False
        else:
            self.members.append(new_member) #add it to the list
            print(f'{new_member.first} {new_member.last} added to the {self.library_name}')
            return True
        
    def save_members(self):
        with open('members.txt', 'w') as file:
            for member in self.members:
                string = member.first + ',' + member.last + ',' + member.member_id + '\n'
                file.write(string)
                
        
    def  load_members(self):
        try:
            with open('members.txt', 'r') as file:
                for line in file:
                    line = line.strip() #removes extra white spaces and newline
                    parts = line.split(',')     #separating values by comma
                    new_member = Member(parts[0], parts[1], parts[2], books_borrowed=[])    #creating a new object
                    self.add_member(new_member)
        except FileNotFoundError:
            print('members.txt is not found')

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

    def find_member(self, member_id):  #helper method to find and return the book from the 'books' list
        for member in self.members:
            if member_id == member.member_id:   #if member is in the list
                return member   
        return

    def display_all_members(self):
        for member in self.members: #loops through 'members' list
            member.display_member_info() #prints in information about each member

    def search_book(self, book_id):
        for book in self.books:
            if book_id == book.book_id:
                print(f'Book found in {self.library_name}.')
                return 
            
        print(f'Sorry! {book_id} is not in the {self.library_name}.')
        return  


    def borrow_book(self, book_id, member): #recieving book id and member object
        if len(member.books_borrowed) < 3:  #calcuting the number of books already borrowed
            for book in self.books:
                    if book_id == book.book_id:
                        if book.available:  #true
                            member.books_borrowed.append(book)  #adding book to the member's borrowed books list
                            book.available = False  #changing availability flag
                            print(f"Book borrowed successfully from {self.library_name}.")
                            return True
                        else:
                            print('Book found but already borrowed.')
                            return False
            print(f'sorry, the book with id {book_id} not found {self.library_name}.')
            return False
        else:
            print(f'Borrow limit for {member.member_id} is full.')
            return False
            
    def return_book(self, book_id, member):
        for book in self.books:
            if book_id == book.book_id:
                if not book.available:  #false
                    if book in member.books_borrowed:   #checks if book is in the list
                        member.books_borrowed.remove(book)  #removing the book from the list
                        book.available = True   #changing availability flag
                        print(f"Book returned successfully to {self.library_name}.")
                        return True
        print(f'sorry, failed to return the book with id {book_id}.')
        return False




class Member:
    def __init__(self, first, last, member_id, books_borrowed):
        self.first = first
        self.last = last
        self.email = first + '.' + last + '@email.com'   
        self.member_id = member_id  
        self.books_borrowed = books_borrowed  

    def display_member_info(self):
        print(f'Member name: {self.first} {self.last} \nMember ID: {self.member_id} \nEmail: {self.email} \nBooks borrowed: ')
        for book in self.books_borrowed:
            print(book.name) 


library = Library('Laar', 'Karachi', books = [], members=[])
library.load_books()    #loads saved books from books.txt
library.load_members()    #loads saved members from members.txt

while True:
    print('\n=====G.M\'s Library=====')
    try:
        chioce = int(input('''
        1. Add Book
        2. Display Books                      
        3. Search Book
        4. Borrow Book
        5. Return Book
        6. Add Member
        7. Display Members
        8. Remove Book
        9. Remove Member
        10. Exit               
        '''))
    except ValueError:
        print('Please enter a umber (1 - 10')
        continue
    match(chioce):
        case 1:
            print('please enter book details')
            title = input('Title: ')
            Author = input('Author: ')
            Book_id = input('Book id: ')
            new_book = Book(title, Author, Book_id, True)
            if library.add_book(new_book): #add book to list
                #if the book is not already in the list and is added
                library.save_books() #save book to books.txt

        case 2:        
            library.display_all_books()

        case 3:
            bookId = input('Please enter the id of book you want to search: ')
            library.search_book(bookId)

        case 4:
            bookId = input('Enter book ID: ')
            memberId = input('Enter your member ID: ')
            member = library.find_member(memberId)
            if member == None:
                print('You entered incorrect id.')
            else:
                if library.borrow_book(bookId, member):
                    library.save_books()
                    library.save_members()

        case 5:
            bookId = input('Enter book ID: ')
            memberId = input('Enter your member ID: ')
            member = library.find_member(memberId)
            if member == None:
                print('You entered incorrect id.')
            else:
                if library.return_book(bookId, member):
                    library.save_books()
                    library.save_members()

                    
        case 6:
            print('please enter member details')
            first = input('First name: ')
            last = input('Last name: ')
            memberId = input('Member id: ')
            new_member = Member(first, last, memberId, books_borrowed=[])
            if library.add_member(new_member):  #add and validates the member by id
                library.save_members()    #saves  members in member.txt

        case 7:
            library.display_all_members()

        case 8:
            bookId = input('Enter book ID: ')
            if library.remove_book(bookId): #if book is removed and list is updated
                library.save_books() #update books.txt
            else:
                print(f'Failed to remove the book with ID {bookId}.')

        case 9:
            memberId = input('Member id: ')
            if library.remove_member(memberId): #if member is removed and list is updated
                library.save_members()  #update books.txt
            else:
                print(f'Failed to remove the member with ID {memberId}.')

        case 10:
            break