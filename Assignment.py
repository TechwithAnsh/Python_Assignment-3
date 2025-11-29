# METHOD OVERLOADING
class Calculator:
    def add(self, a=0, b=0, c=0):
        return a + b + c

print("METHOD OVERLOADING")
calc = Calculator()
print("Add 1 number:", calc.add(5))
print("Add 2 numbers:", calc.add(5, 10))
print("Add 3 numbers:", calc.add(5, 10, 20))


# METHOD OVERRIDING
class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):    
    def sound(self):   
        print("Dog barks")

print("\nMETHOD OVERRIDING")
dog = Dog()
dog.sound()


# CONSTRUCTORS
class Student:
    # Constructor: works as default + parameterized
    def __init__(self, name=None, roll=None):
        self.name = name
        self.roll = roll

    def show(self):
        if self.name is None and self.roll is None:
            print("\nDEFAULT CONSTRUCTOR")
            print("No data given")
        else:
            print("\nPARAMETERIZED CONSTRUCTOR")
            print("Name:", self.name)
            print("Roll No:", self.roll)


# Object using Default Constructor (no values)
s1 = Student()
s1.show()

# Object using Parameterized Constructor (with values)
s2 = Student("Ansh Kumar", 2501060140)
s2.show()