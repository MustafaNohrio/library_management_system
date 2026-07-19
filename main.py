from library import Library
from member import Member
from book import Book

library = Library('Laar', 'Karachi', books = [], members=[])
library.load_books()    #loads saved books from books.txt
library.load_members()    #loads saved members from members.txt

while True:
    print(f'\n===== Welcome to{library.library_name} =====')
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