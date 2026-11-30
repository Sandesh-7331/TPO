'''
import math

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_name(self):
        return self.name

    def get_age(self):
        return self.age


e1 = Person("Sandesh", 23)

print(e1.name)
print(e1.age)

e_age = e1.get_age()

class Circle:
    def __init__(self, radius):
        self.radius = radius

    

    def area(self):
        return math.pi * self.radius * self.radius

radius = float(input("Enter the radius of the circle: "))

c = Circle(radius)

print("Area of circle:", c.area())

class Course_info:

    collegeName = "Saraswati College of Engineering"

    def __init__(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration

    def showInfo(self):
        print("My course is:", self.course_name)
        print("Duration:", self.duration)
        print("College Name:", Course_info.collegeName)
  
c1 = Course_info("Python", "3 Months")
c2 = Course_info("Java", "6 Months")
c3 = Course_info("Data Science", "8 Months")
c4 = Course_info("Machine Learning", "5 Months")
c5 = Course_info("Web Development", "4 Months")

c1.showInfo()
c2.showInfo()
c3.showInfo()
c4.showInfo()
c5.showInfo()


class Bank:
     def __init__(self, account_number, balance):
         self.account_number = account_number
         self.balance = balance

     def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount}. New balance is {self.balance}.")
    

b1 = Bank("123456789", 2000)
b1.deposit(3000)

'''
class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def show_info(self):
        print(f"Dog Name: {self.name}, Breed: {self.breed}")

d1 = Dog("Buddy", "Golden Retriever")
d2 = Dog("Max", "German Shepherd")
d3 = Dog("Bella", "Labrador")
d4 = Dog("Charlie", "Bulldog")
d5 = Dog("Lucy", "Poodle")


d1.show_info()
d2.show_info()
d3.show_info()
d4.show_info()
d5.show_info()


class car:
    def __init__(self, name, brand, color, year):
        self.name = name
        self.brand = brand
        self.color = color
        self.year = year

    def show_info(self):
        print(f"Car Name: {self.name}, Brand: {self.brand}, Color: {self.color}, Year: {self.year}")

        if self.year < 2000:
            print("This is an old car.")
        else:
            print("This is a new car.")


c1 = car("Civic", "Honda", "Red", 2018)
c2 = car("Fortuner", "Toyota", "Black", 2020)
c3 = car("Mustang", "Ford", "white", 2015)
c4 = car("Sonet", "Kia", "white", 2026)
c5 = car("Swift", "Maruti", "Blue", 2010)

c1.show_info()
c2.show_info()
c3.show_info()
c4.show_info()
c5.show_info()

    