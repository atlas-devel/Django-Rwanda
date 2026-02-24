from .core import Book, Library, User


def main():
    # Create users
    admin = User("Leon", "Admin")
    user1 = User("Oliver", "User")

    # Create library
    library = Library()

    # Create books
    book1 = Book("Python Basics", "Leon", 200)
    book2 = Book("Advanced Python", "John", 350)

    # Admin adds books
    library.add_book(admin, book1)
    library.add_book(admin, book2)

    print("\n--- Library Books ---")
    for book in library:
        print(book)

    print("\n--- Borrowing Book ---")
    library.borrow_book(book1)

    print("\n--- Returning Book ---")
    library.return_book(book1)

    print("\n--- Duck Typing Test ---")

    class RandomItem:
        def __init__(self, title):
            self.title = title

    random = RandomItem("Mystery Object")
    library.borrow_item(random)


if __name__ == "__main__":
    main()
