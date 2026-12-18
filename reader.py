from entity_classes.person import Person
class Reader(Person):
    #Constructor:
    def __init__(self, name:str, surname:str):
        super().__init__(name, surname)
        self.__libraryID = -1;
        self.__checkedOutBooks = [-1,-1,-1] # every reader has a maximum of 3 books to check out.
    #Getters and Setters:
    def get_libraryID(self)-> int:
        return self.__libraryID
    def get_checkedOutBooks(self)-> list:
        return self.__checkedOutBooks
    def set_libraryID(self, libraryID:int)-> None:
        self.__libraryID = libraryID
    def add_checkedOutBook(self, bookID:int)-> list:
        for i in range(len(self.__checkedOutBooks)):
            if self.__checkedOutBooks[i] == -1:
                self.__checkedOutBooks[i] = bookID
                return self.__checkedOutBooks
        #exception handling (there is no space to add another book)
        raise ValueError("Reader has already checked out the maximum number of books.")
    def check_in_particular_book(self, bookID:int)-> list:
        for i in range(len(self.__checkedOutBooks)):
            if self.__checkedOutBooks[i] == bookID:
                self.__checkedOutBooks[i] = -1
                return self.__checkedOutBooks
        #exception handling (bookID not found in checkedOutBooks)
        raise ValueError("Book ID not found in reader's checked out books.")
    def get_name(self)-> str:
        return super().get_name()
    def get_surname(self)-> str:
        return super().get_surname()
    def set_name(self, name:str)-> None:
        super().set_name(name)
    def set_surname(self, surname:str)-> None:
        super().set_surname(surname)
    