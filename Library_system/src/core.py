from .utils import track_access, permission_check


# 🔹 User class (simple)
class User:
    """
    Represents a user in the system.
    """

    def __init__(self, name, role):
        self.name = name
        self.role = role


# 🔹 Book class
class Book:
    """
    Represents a book with title, author, and number of pages.
    """

    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.is_borrowed = False

    # Magic method: Pretty print
    def __str__(self):
        return f"{self.title} by {self.author}"

    # Magic method: len(book) returns number of pages
    def __len__(self):
        return self.pages

    # Magic method: compare books by title + author
    def __eq__(self, other):
        if not isinstance(other, Book):
            return False
        return self.title == other.title and self.author == other.author


# 🔹 Library class
class Library:
    """
    Stores books and allows adding, borrowing, and returning.
    """

    def __init__(self):
        self._books = []

    # Make library iterable
    def __getitem__(self, index):
        return self._books[index]

    def __len__(self):
        return len(self._books)

    # Add book (Admin only)
    @permission_check("Admin")
    def add_book(self, user, book):
        self._books.append(book)
        print(f"{book.title} added to library.")

    # Borrow a book
    @track_access
    def borrow_book(self, book):
        if book in self._books and not book.is_borrowed:
            book.is_borrowed = True
            print(f"{book.title} borrowed successfully!")
        else:
            print(f"{book.title} is not available.")

    # Return a book
    @track_access
    def return_book(self, book):
        if book in self._books and book.is_borrowed:
            book.is_borrowed = False
            print(f"{book.title} returned successfully!")
        else:
            print(f"{book.title} was not borrowed.")

    # Duck typing: borrow any item with .title
    def borrow_item(self, item):
        if hasattr(item, "title"):
            print(f"Borrowing item: {item.title}")
        else:
            print("This item cannot be borrowed.")
