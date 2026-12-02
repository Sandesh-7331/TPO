#calculator program
'''class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def multiply(self):
        return self.a * self.b

    def divide(self):
            return self.a / self.b
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
c1 = Calculator(num1, num2)
print("Addition:", c1.add())
print("Subtraction:", c1.subtract())
print("Multiplication:", c1.multiply())
print("Division:", c1.divide())'''

#Circle program
'''import math
class Shape:
    def calc_area():
        pass
    def calc_peri(self):
        pass
    
class Circle(Shape): 
    def __init__(self, r):
        self.r = r
 
    def calc_area(self):
        return math.pi * self.r * self.r

    def calc_peri(self):
        return 2 * math.pi * self.r


c = Circle(5)
print("Area of circle:", round(c.calc_area(), 2))
print("Perimeter of circle:", round(c.calc_peri(), 2))'''



#new calculations program

'''class Animal:
    def gatname():
        pass
    def noofLegs():
        pass
    
class Dog(Animal):
    def __init__(self,name,legs):
        self.name= name
        self.legs=legs
        
    def getName(self):
        return self.name
    
    def noofLegs(self):
        return self.legs
    
name="Puppy"
legs=4
d1=Dog(name,legs)
print("name of Dog is: ",d1.getName())
print("number of legs of dog: ", d1.noofLegs())   ''' 
    
    

''' #Use of super keyword
class Company:
    def get_company_name(self):
        print("In parent class company")
        return "Google"
    
class Employee(Company):
    def info(self):
        c_name=super().get_company_name()
        print("john works at ", c_name)
        
emp=Employee()
emp.info()
#emp.get_company_name() '''

'''#multilevel 
class vehicle:
    def vehicle_info(self):
        print("this is vehicle")

class car(vehicle):
    def car_info(self):
        print("this is car")
        
class Electric(car):
    def electric_info(self):
        print("This is an electric vehicle")
        
e1= Electric()

e1.vehicle_info()
e1.car_info()
e1.electric_info()'''



'''#multilevel with new code
class Father:
    def father_info(self):
        print("I am father ")

class Son(Father):
    def son_info(self):
        print("I am son ")
        
class Grandson(Son):
    def grand_info(self):
        print ("I am Grandson")

g1= Grandson()
g1.father_info() 
g1.son_info()
g1.grand_info()'''

    
    
'''#multiple inheritance
# Parent class 1
class Person:
    def person_info(self, name, age):
        print('Inside Person class')
        print('Name:', name, 'Age:', age)


# Parent class 2
class Company:
    def company_info(self, company_name, location):
        print('Inside Company class')
        print('Name:', company_name, 'location:', location)


# Child class
class Employee(Person, Company):
    def Employee_info(self, salary, skill):
        print('Inside Employee class')
        print('Salary:', salary, 'Skill:', skill)


# Create object of Employee
emp = Employee()
emp.person_info("Rohan", 21)
emp.company_info("Tech Mahindra", "Mumbai")
emp.Employee_info(30000, "software testing")'''


'''#Hybrid inheritance
class vehicle:
    def vehicle_info(self):
        print("This is a vehicle.")

class car(vehicle):
    def car_info(self):
        print("This is a car.")

class Trunck(vehicle):
    def truck_info(self):
        print("This is a truck.")

#sports car can inherit from car class and vehicle class
class SportsCar(car, vehicle):
    def sports_car_info(self):
        print("This is a sports car.")

#create object of SportsCar
s_car = SportsCar()

s_car.vehicle_info()  # Inherited from vehicle class
s_car.car_info()      # Inherited from car class
s_car.sports_car_info() # Inherited from sports car class'''


'''class Vehicle:
    def info(self):
        print("This is vehicle")

class Car(Vehicle):#child 1
    def car_info(self,name):
        print("car name is:",name)

class Truck(Vehicle):
    def truck_info(self,name):
        print("truck name is:",name)


obj1 = Car()
obj1.info()
obj1.car_info("BMW")

obj2 = Truck()
obj2.info()
obj2.truck_info('Ford')'''

'''#Encapsulation
class Student:
    def __init__(self, name, rollno, marks):
        self.name=name
        self.rollno=rollno
        self.marks=marks
        
    def display(self):
        print("Name: ", self.name)
        print("Roll no: ",self.rollno)
        print(" Marks: ", self.marks)
        
class StudentMgtSystem:
    def __init__(self):
        self.studentList=[]
        
    def add_student(self,name,rollno,marks):
        student=Student(name, rollno, marks)
        self.studentList.append(student)
        
    def display_student(self):
        for Student in self.studentList:
            Student.display()
    
    def find_student(self, rollno):
        for student in self.studentList:
            if student.rollno== rollno:
                return student
        
            
def main():
    system= StudentMgtSystem()
    system.add_student("Rohan", 10, 34)
    system.add_student("Sumit", 14, 55)
    Student= system.find_student(14)
    Student.display()  
    #system.display_student()
        
if __name__== "__main__":
    main()'''
    
    
class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
        print()


class StudentManagementSystem:
    def __init__(self):
        self.studentlist = []

    def add_student(self, roll_no, name, marks):
        student = Student(roll_no, name, marks)
        self.studentlist.append(student)
        print("Student added successfully!")

    def display_students(self):
        if not self.studentlist:
            print("No student record found")
            return

        for student in self.studentlist:
            student.display()

    def find_student(self, roll_no):
        for student in self.studentlist:
            if student.roll_no == roll_no:
                return student

        return None

    def delete_student(self, roll_no):
        for student in self.studentlist:
            if student.roll_no == roll_no:
                self.studentlist.remove(student)
                print("Student deleted successfully!")
                return

        print("Student not found!")


def main():
    system = StudentManagementSystem()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. Find Student")
        print("3. Delete Student")
        print("4. Display All Students")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            roll_no = int(input("Enter roll number: "))
            name = input("Enter student name: ")
            marks = int(input("Enter marks: "))

            system.add_student(roll_no, name, marks)

        elif choice == 2:
            roll_no = int(input("Enter roll number to find: "))

            student = system.find_student(roll_no)

            if student:
                student.display()
            else:
                print("Student not found!")

        elif choice == 3:
            roll_no = int(input("Enter roll number to delete: "))

            system.delete_student(roll_no)

        elif choice == 4:
            system.display_students()

        elif choice == 5:
            print("Exiting program...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()