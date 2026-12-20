
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully")

    def remove_book(self, title):
        for book in self.books:
            if book.title == title:
                self.books.remove(book)
                print("Book removed successfully")
                break
        else:
            print("Book not found")

    def issue_book(self, title):
        for book in self.books:
            if book.title == title:
                if book.is_available:
                    book.is_available = False
                    print("Book issued successfully")
                else:
                    print("Book is already issued")
                break
        else:
            print("Book not found")

    def return_book(self, title):
        for book in self.books:
            if book.title == title:
                if not book.is_available:
                    book.is_available = True
                    print("Book returned successfully")
                else:
                    print("Book is already available")
                break
        else:
            print("Book not found")

    def display_books(self):
        for book in self.books:
            status = "Available" if book.is_available else "Issued"
            print(f"{book.title} | {book.author} | {status}")


# Creating book objects
a = Book("Python", "Andrew")
b = Book("Machine Learning", "John")

# Creating library object
library = Library()

# Adding books
library.add_book(a)
library.add_book(b)

# Issuing and returning
library.issue_book("Python")
library.issue_book("Python")
library.return_book("Python")

# Removing a book
library.remove_book("Machine Learning")

# Display remaining books
library.display_books()


        
