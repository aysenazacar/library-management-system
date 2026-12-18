from entity_classes.librarian import Librarian
from entity_classes.reader import Reader
from entity_classes.book import Book
from entity_classes.file_manager import FileManager

def main():
    # Create a librarian
    librarian = Librarian()

    # Create a reader account
    reader_1 = librarian.create_reader_account("John", "Doe")
    reader_2 = librarian.create_reader_account("Jane", "Smith")
    # Create a book
    book_1 = librarian.create_book("The Great Gatsby")
    book_2 = librarian.create_book("To Kill a Mockingbird")
    librarian.check_out_book_for_particular_reader(book_1, reader_2)
    librarian.check_out_book_for_particular_reader(book_2, reader_1)

main()