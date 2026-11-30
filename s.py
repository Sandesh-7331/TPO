'''import math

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
'''

class Bank:
     def __init__(self, account_number, balance):
         self.account_number = account_number
         self.balance = balance

     def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount}. New balance is {self.balance}.")
    

b1 = Bank("123456789", 2000)
b1.deposit(3000)
