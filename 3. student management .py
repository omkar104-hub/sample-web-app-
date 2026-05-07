# Base class
class Person:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Name:", self.name)


# Derived class using inheritance
class Student(Person):
    def __init__(self, name, roll_no, marks):
        super().__init__(name)
        
        # Encapsulation
        self.__roll_no = roll_no
        self.__marks = marks

    # Polymorphism
    def display(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.__roll_no)
        print("Marks:", self.__marks)


# Object creation
s1 = Student("Omkar", 101, 89)

# Method call
s1.display()