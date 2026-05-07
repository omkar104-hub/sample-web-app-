# Base class
class Person:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Name:", self.name)


# Derived class using inheritance
class Member(Person):
    def __init__(self, name, member_id, book):
        super().__init__(name)

        # Encapsulation
        self.__member_id = member_id
        self.__book = book

    # Polymorphism
    def display(self):
        print("Member Name:", self.name)
        print("Member ID:", self.__member_id)
        print("Book Issued:", self.__book)


# Object creation
m1 = Member("Omkar", 101, "Python Programming")

# Method call
m1.display()