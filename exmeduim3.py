class Book:
    """Represents a book in the library with title, author, year, and checkout status."""

    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.is_checked_out = False  # Default status is not checked out

    def checkout(self):
        """Sets the book's status to checked out."""
        if not self.is_checked_out:
            self.is_checked_out = True
            return f"'{self.title}' has been checked out."
        else:
            return f"'{self.title}' is already checked out."

    def return_book(self):
        """Sets the book's status to available."""
        if self.is_checked_out:
            self.is_checked_out = False
            return f"'{self.title}' has been returned."
        else:
            return f"'{self.title}' was not checked out."

    def __str__(self):
        """Returns a string representation of the book."""
        return f"{self.year} by {self.author} (Checked out: {self.is_checked_out})"


class Library:
    """Manages a collection of books."""

    def __init__(self):
        self.collection = []  # List to store Book objects

    def add_book(self, book):
        """Adds a book object to the library's collection."""
        self.collection.append(book)
        return f"'{book.title}' added to the library."

    def list_books(self):
        """Prints details of all books currently in the collection."""
        if not self.collection:
            print("The library collection is currently empty.")
            return
        print("Library Collection:")
        for book in self.collection:
            print(f"- {book.title}: {book}") # Uses the Book's __str__ method

    def find_book(self, title):
        """Finds and returns a book object by its title (case-insensitive)."""
        for book in self.collection:
            if book.title.lower() == title.lower():
                return book
        return None  # Return None if no matching book is found


# --- Example Usage ---

# 1. Create a Library instance
my_library = Library()

# 2. Create Book instances
book1 = Book("1984", "George Orwell", 1949)
book2 = Book("Brave New World", "Aldous Huxley", 1932)
book3 = Book("The Hitchhiker's Guide to the Galaxy", "Douglas Adams", 1979)

# 3. Add books to the library
my_library.add_book(book1)
my_library.add_book(book2)
my_library.add_book(book3)

# 4. List all books in the library
my_library.list_books()

# 5. Find a book and perform an action
found_book = my_library.find_book("1984")
if found_book:
    print(f"\nFound book: {found_book.title}")
    print(found_book.checkout()) # Checkout the book
else:
    print("\nBook not found.")

# 6. List books again to see the status change
my_library.list_books()

# 7. Return the book
if found_book:
    print(found_book.return_book())

# 8. List books one last time
my_library.list_books()
