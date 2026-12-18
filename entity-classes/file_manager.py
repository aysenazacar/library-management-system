from entity_classes.reader import Reader
from entity_classes.book import Book
import operator
class FileManager:
    #Constructor:
    def __init__(self):
        pass

    #Books File Methods:
    @staticmethod
    def number_of_books_in_file(file_path:str)-> int:
        with open(file_path, 'r') as file:
            lines = file.readlines()
            return len(lines)
    #CRUD Operations for Books: Adding books, deleting books, updating books, also reading books from file.
    @staticmethod
    def add_book_to_file(file_path:str, book: Book)-> None:
        with open(file_path, 'r') as file:
            lines = file.readlines()
            for line in lines:
                if operator.contains(line, f"{book.get_name()}"):
                    raise ValueError("Book with this ID already exists.")
        book.set_bookID(FileManager.number_of_books_in_file(file_path)+1)
        with open(file_path, 'a') as file:
            file.write(f"{book.get_bookID()},{book.get_name()},{book.get_current_readerID()}\n")
    @staticmethod
    def delete_book_from_file(file_path: str, bookID: int)-> None:
        with open(file_path, 'r') as file:
            lines = file.readlines()
        with open(file_path, 'w') as file:
            for line in lines:
                if not line.startswith(f"{bookID},"):
                    file.write(line)
    @staticmethod
    def update_book_in_file(file_path: str, book: Book)-> None:
        with open(file_path, 'r') as file:
            lines = file.readlines()
        with open(file_path, 'w') as file:
            for line in lines:
                if line.startswith(f"{book.get_bookID()},"):
                    file.write(f"{book.get_bookID()},{book.get_name()},{book.get_current_readerID()}\n")
                else:
                    file.write(line)

    #Readers File Methods:
    @staticmethod
    def number_of_readers_in_file(file_path:str)-> int:
        with open(file_path, 'r') as file:
            lines = file.readlines()
            if(lines == []):
                return 0
            return len(lines)
    @staticmethod
    def create_reader_account_in_file(file_path: str, reader:Reader)-> None:
        #Detecting the number of readers, then determining the next libraryId:
        reader.set_libraryID(FileManager.number_of_readers_in_file(file_path)+1)
        #writing the reader's information to the file [libraryID, name, surname, checkedOutBooks]
        with open(file_path, 'r') as file:
            lines = file.readlines()
            for line in lines:
                if operator.contains(line, f"{reader.get_name()},{reader.get_surname()}"):
                    raise ValueError("Reader with this library ID already exists.")
        with open(file_path, 'a') as file:
            file.write(f"{reader.get_libraryID()},{reader.get_name()},{reader.get_surname()},{reader.get_checkedOutBooks()}\n")
    @staticmethod
    def update_reader_in_file(file_path: str, reader: Reader)-> None:
        #updating the reader's data:
        updating_line = f"{reader.get_libraryID()},{reader.get_name()},{reader.get_surname()},{reader.get_checkedOutBooks()}\n"
        #reading the file line by line:
        with open(file_path, 'r') as file:
            lines = file.readlines()
        #revise the file concerned with updated reader's data:
        with open(file_path, 'w') as file:
            for line in lines:
                if line.startswith(f"{reader.get_libraryID()},"):
                    file.write(updating_line)
                else:
                    file.write(line)
        
    @staticmethod
    def find_reader_in_file(file_path: str, libraryID: int)-> Reader:
        with open(file_path, 'r') as file:
            lines = file.readlines()
            for line in lines:
                if line.startswith(f"{libraryID},"):
                    parts = line.strip().split(',')
                    reader = Reader(parts[1], parts[2])
                    reader.set_libraryID(int(parts[0]))
                    reader.set_checkedOutBooks(eval(parts[3]))
                    return reader
        raise ValueError("Reader not found in file.")