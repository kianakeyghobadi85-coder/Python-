class Book:
    """A book with a title, author and price."""

    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def get_info(self):
        """Return formatted book information."""
        return f"Title: {self.title} | Author: {self.author} | Price: {self.price}"


book1 = Book("Clean Code", "Robert C. Martin", 30)
print(book1.get_info())
