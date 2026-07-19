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
