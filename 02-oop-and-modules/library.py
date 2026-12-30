class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True

    def display(self):
        status = "Available" if self.is_available else "Borrowed"
        print(f"{self.title} by {self.author} - {status}")

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def show_books(self):
        if not self.books:
            print("No books in library")
            return
        for book in self.books:
            book.display()

# Example
lib = Library()
lib.add_book(Book("Atomic Habits", "James Clear"))
lib.add_book(Book("Rich Dad Poor Dad", "Robert Kiyosaki"))
lib.show_books()