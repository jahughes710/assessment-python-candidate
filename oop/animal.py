# from randomFolder import random_file
#
# print(random_file(1,10)) # can't call random_file since it is not a module, it is just a file in a folder

# Object-Oriented Programming Example: Animals and birds

from abc import ABC, abstractmethod

# Base abstract class for all animals
class Animal(ABC):
    def __init__(self, name: str, age: int):
        self._name = name
        self.__age = age
        self._energy = 100


    def speak(self) -> str:
        pass
    

    def eat(self, food_amount: int = 20) -> str:
        pass


    def sleep(self) -> str:
        pass