class Book:
    #Constructor:
    def __init__(self, name:str):
        self.__name = name
        self.__bookID = -1;
        self.__current_readerID = -1;
    #Getters and Setters:
    def get_name(self)-> str:
        return f"{self.__name}"
    def get_bookID(self)-> int:
        return self.__bookID
    def get_current_readerID(self)-> int:
        return self.__current_readerID
    def set_name(self, name:str)-> None:
        self.__name = name
    def set_bookID(self, bookID:int)-> None:
        self.__bookID = bookID
    def set_current_readerID(self, current_readerID:int)-> None:
        self.__current_readerID = current_readerID
    def check_availability(self)-> bool:
        return self.__current_readerID == -1