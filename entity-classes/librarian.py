from entity_classes.reader import Reader
from entity_classes.book import Book
from entity_classes.file_manager import FileManager

class Librarian():
    #Constructor:
    def __init__(self):
        pass
    @staticmethod
    def create_reader_account(name:str, surname:str)-> Reader:
        reader = Reader(name, surname)
        FileManager.create_reader_account_in_file("readers.txt", reader)
        return reader
    @staticmethod
    def create_book(name:str)-> Book:
        book = Book(name)
        FileManager.add_book_to_file("books.txt", book)
        return book
    @staticmethod
    def check_out_book_for_particular_reader(book: Book, reader: Reader)-> None:
        if not book.check_availability():
            raise ValueError("Book is not available for checkout.")
        elif (len([b for b in reader.get_checkedOutBooks() if b != -1]) >= 3):
            raise ValueError("Reader has already checked out the maximum number of books.")
        reader.add_checkedOutBook(book.get_bookID())
        book.set_current_readerID(reader.get_libraryID())
        FileManager.update_book_in_file("books.txt", book)
        FileManager.update_reader_in_file("readers.txt", reader)
    @staticmethod
    def check_in_book(book: Book)-> None:        
        if not book.check_availability():
            reader = FileManager.find_reader_in_file("readers.txt", book.get_current_readerID())
            book.set_current_readerID(-1)
            reader.check_in_particular_book(book.get_bookID())
            FileManager.update_book_in_file("books.txt", book)
            FileManager.update_reader_in_file("readers.txt", reader)
            return
        #exception handling
        raise ValueError("Book is already checked in.")