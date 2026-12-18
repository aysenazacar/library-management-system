from abc import ABC, abstractmethod
class Person(ABC):
    # Constructor:
    def __init__(self, name: str, surname: str):
        self.__name = name
        self.__surname = surname
    # Getters and Setters:
    @abstractmethod
    def get_name(self)-> str:
        return f"{self.__name}"
    @abstractmethod
    def get_surname(self)-> str:
        return f"{self.__surname}"
    @abstractmethod
    def set_name(self, name: str)-> None:
        self.__name = name
    @abstractmethod
    def set_surname(self, surname: str)-> None:
        self.__surname = surname