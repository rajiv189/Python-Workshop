# Learning class


#creating class
class myClass:
    myVar=5

#defining object for class
meroObj1=myClass()  #Here object is 'meroObj1'
print(meroObj1.myVar) 






#######
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def printName(self):
        print(f'My name is {self.name}')

    def printAge(self):
        print(f'My age is {self.age}')

p1 = Person('Rajiv', 21)
p1.printName()
p1.printAge() 

# Inheritance

# Let's create a child class for Person

class Student(Person):
    def __init__(self, name, age, crn):
        super().__init__(name, age)
        self.crn = crn

    def printCRN(self):
        print(f'My CRN is {self.crn}')

s1 = Student('PuriG', 21, '12345')
s1.printAge()
s1.printName()
s1.printCRN()


#Encapsulation

# __ is private, _ is protected in python

# get and set in python

#polymorphism



class Bird:
    def fly(self):
        pass

class Penguin(Bird):
    def fly(self):
        print("Penguins cannot fly.")

class Sparrow(Bird):
    def fly(self):
        print("Sparrows can fly.")

def show_flying_ability(bird):
    bird.fly()

# Create instances of Penguin and Sparrow
penguin = Penguin()
sparrow = Sparrow()

# Demonstrate polymorphism
show_flying_ability(penguin)  # Output: Penguins cannot fly.
show_flying_ability(sparrow)  # Output: Sparrows can fly.

