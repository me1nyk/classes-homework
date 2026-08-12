class Book:
    """Represents a single book with a title."""

    def __init__(self, title):
        self.title = title

class Library:
    """
    Represents a library that holds a list of available Book objects
    and lets you check them out by title.

    checkout(title):
    - If a book with this title is in available_books, remove it from
      the list and return "You checked out {title}"
    - If no book with this title is available, return
      "{title} is not available"

    Example:
    lib = Library()
    lib.add_book(Book("Dune"))
    lib.add_book(Book("1984"))
    lib.checkout("Dune")   -> "You checked out Dune"
    lib.checkout("Dune")   -> "Dune is not available"  (already checked out)
    """

    def __init__(self):
        self.available_books = []

    def add_book(self, book):
        self.available_books.append(book)

    def checkout(self, title):
        for book in self.available_books:
            if book.title == title:
                self.available_books.remove(book)
                return f"You checked out {title}"
            return f"{title} is not available"