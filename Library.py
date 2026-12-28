
from abc import ABC, abstractmethod


class Book:
    def __init__(self, name):
        self.name = name
        self.available = True


class Library:
    def __init__(self, book_names):
        self.books = [Book(name) for name in book_names]

    def available_books(self):
        return [book for book in self.books if book.available]


class Member(ABC):
    def __init__(self, name, requested_books, requested_count, borrowing_days):
        self.name = name
        self.requested_books = requested_books
        self.requested_count = requested_count
        self.borrowing_days = borrowing_days
        self.borrowed_books = []

    def borrow(self, library):

        if len(self.requested_books) != self.requested_count:
            return "Requested count does not match book list"

        if not self.max_borrow():
            return "Borrowing limit exceeded"

        for book_name in self.requested_books:
            found = False

            for book in library.books:
                if book_name == book.name:
                    found = True

                    if book.available:
                        book.available = False
                        self.borrowed_books.append(book)
                        print(book.name, "borrowed successfully")
                    else:
                        print(book.name, "is not available")

                    break

            if not found:
                print(book_name, "does not exist in library")

        return "Borrowing process completed"

    @abstractmethod
    def max_borrow(self):
        pass

    @abstractmethod
    def days(self):
        pass

    def show_borrowed_books(self):
        print("\nBooks borrowed by", self.name)

        for book in self.borrowed_books:
            print(book.name)

    def return_book(self, book_name):

        for book in self.borrowed_books:
            if book_name == book.name:

                book.available = True
                self.borrowed_books.remove(book)

                late_days = self.days()
                fine_amount = self.fine(late_days)

                print(book.name, "returned successfully")
                print("Fine: ₹", fine_amount)

                return fine_amount

        return "You have not borrowed this book"

    def fine(self, late_days):
        return 5 * late_days


class Student(Member):
    def max_borrow(self):
        return self.requested_count <= 3

    def days(self):
        return max(0, self.borrowing_days - 7)


class Teacher(Member):
    def max_borrow(self):
        return self.requested_count <= 5

    def days(self):
        return max(0, self.borrowing_days - 14)


class Premium(Member):
    def max_borrow(self):
        return self.requested_count <= 8

    def days(self):
        return max(0, self.borrowing_days - 30)


def create_library_system():

    library = Library([
        "maths",
        "science",
        "atomic habit",
        "rich dad poor dad",
        "can't hurt me",
        "python",
        "java"
    ])

    members = [
        Student("aarya", ["maths", "science"], 2, 6),
        Student("ananya", ["atomic habit"], 1, 14),
        Teacher("shiva", ["rich dad poor dad", "bhasmya"], 2, 18),
        Premium("Priya", ["java"], 1, 18)
    ]

    return library, members


def main():

    library, members = create_library_system()

    # Borrow books
    for member in members:
        print("\nMember:", member.name)
        print(member.borrow(library))

    # Display borrowed books
    for member in members:
        member.show_borrowed_books()

    # Return a book
    print("\nReturning book:")
    print(members[2].return_book("rich dad poor dad"))

    # Display available books
    print("\nAvailable books in library:")

    for book in library.available_books():
        print(book.name)


main()
