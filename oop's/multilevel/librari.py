# 7. A library lends items, then books, and finally eBooks.
# Inheritance Chain: LibraryItem → Book → EBook
# Class Method: Track how many items are borrowed.
# Static Method: Validate if a file format is supported (pdf, epub).
# Question: Implement the hierarchy. Use the class method to count borrowed items.
# Use the static method to check file formats.
class libraryItem:
    countb = 0
    counteb = 0

    @classmethod
    def countbook(cls):
        libraryItem.countb += 1

    @classmethod
    def countEBook(cls):
        libraryItem.counteb += 1

    @classmethod
    def display(cls):
        print(libraryItem.countb, libraryItem.counteb)


class book(libraryItem):
    def __init__(self):
        super().__init__()
        libraryItem.countbook()


class Ebook(libraryItem):
    def __init__(self):
        super().__init__()
        libraryItem.countEBook()


obj1 = Ebook()
obj1 = book()
obj1 = Ebook()
obj1 = book()
obj1 = Ebook()
obj1 = book()
obj1 = Ebook()
obj1 = book()
obj1 = book()
obj1 = book()
obj1.display()
