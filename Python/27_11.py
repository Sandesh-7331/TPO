#Bank code with try and except
'''balance = 8000
isrunning = True

def withdraw():
    global balance

    try:
        amount = float(input("Enter withdrawal amount: "))

        if amount > 0 and amount <= balance:
            balance = balance - amount
            print("Withdrawal Successful")
            print("Remaining Balance =", balance)
        else:
            print("Insufficient Balance or Invalid Amount")

    except ValueError:
        print("Please enter a valid number")


def deposit():
    global balance

    try:
        amount = float(input("Enter deposit amount: "))

        if amount > 0:
            balance = balance + amount
            print("Deposit Successful")
            print("Updated Balance =", balance)
        else:
            print("Invalid Amount")

    except ValueError:
        print("Please enter a valid number")


def show_balance():
    print("Current Balance =", balance)


def exit_atm():
    global isrunning
    print("Thank you for using ATM")
    isrunning = False


while isrunning:

    print("\n1. Withdraw")
    print("2. Deposit")
    print("3. Show Balance")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            withdraw()

        elif choice == 2:
            deposit()

        elif choice == 3:
            show_balance()

        elif choice == 4:
            exit_atm()

        else:
            print("Invalid Choice")

    except ValueError:
        print("Please enter a valid choice")'''
        


#try except using number and divsion
'''try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    result = a / b
    print("Division =", result)

except ZeroDivisionError:
    print("Invalid: Cannot divide by zero")

except ValueError:
    print("Invalid Input") '''  
    
       
'''try:
    num= int(input("enter any number: "))
    result= 100/num
    print("result=", result)
except ZeroDivisionError:
    print("dont enter 0, it will give you error")
except ValueError:
    print("invalid input, please enter valid input")
except NameError:
    print("variable is not declared")
finally:
    print(" in finally block ")'''
    

#for loop
'''for x in range(5):
    #print("hello world")
    #print(x)
'''

'''sum=0
for x in range(10,21):
    sum=sum+x
    #print(x) 
print("sum: ",sum)'''

'''sum=0
for x in range(10,21,2):
    sum=sum+x
    #print(x)
print(sum)'''



'''student_list= ["neha", "amit", "john", "seema"]
print(student_list)
student_list[2]="Janvi"
print(student_list[2])'''

'''for student in student_list:
    print(student)'''


#list    
'''print("before")
employee_list=["Rohan", "Sakshi", "Aryan", "Siddharth","neha"]
print(employee_list)
print("before")
employee_list2=["Prachi","shivani"]
print(employee_list2)
employee_list.append("Ram")
print("after")
employee_list.remove("neha")
print(employee_list)'''



#dictionary
'''student_dict={
    "roll_no":12,
    "name":"ram",
    "std":9,
    "marks":90,
    "marks":100  #it will not give error but will overwrite it
}
print(student_dict)'''

'''roll=student_dict["roll_no"]
print("Roll no= ",roll)

roll_get= student_dict.get("roll_no")
print("by using get function roll no =",roll_get)'''

#adding new key value pair
'''student_dict["school"]="Saraswati"
print(student_dict)

#print all keys
allkeys= student_dict.keys()
print(allkeys)

#print all values
allvalues=student_dict.values()
print(allvalues)'''

'''for student_key in student_dict.keys():
    print(student_key)
    
for student_values in student_dict.values():
    print(student_values)'''



#creating new dictionry

'''employee={
    "emp_id":10,
    "emp_name":"Rohan",
    "emp_dept":"IT",
    "emp_salary":10000,
    "emp_experience":"10 years"
}

#print(new_dict)

#Q1
employee["emp_joinDT"]=2025
print(employee)

#Q2
print("Employee Department name")
department_get=employee.get(emp_dept)


#Q3
print("All Keys")
print(employee.keys())

#Q4
print("All Values")
print(employee.values())

#Q5
print("Keys One by One")
for key in employee:
    print(key)
    
#Q6
print("Values One by One")
for value in employee.values():
    print(value)'''
    
    
'''def deco_example(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper


#syntax is like greet = deco_example(greet).decorator call
#functions wrapper(user defined) and call greet
@deco_example
def greet():
    print("Hello world")

greet()'''


'''def changecase(func):
    def myinner():
        return func().upper()
    return myinner

@changecase
def myfunct():
        return 'hello world'
    
@changecase
def otherfunct():
    return "by by"

print(myfunct())
print(otherfunct())'''

#game making
import random

print("welcome to rock-paper-scissors!\n")
print("winning rules:")
print("Rock vs Paper -> Paper Wins")
print("Rock vs Scissors -> Rock Wins")
print("Paper vs Scissors -> Scissors wins\n")

print("choose an option :\n1.Rock  \n2.Paper \n3.Scissors \n4.Exit")
ch=int(input("enter your choice"))
print("user choice ==",ch)

comp_ch=random.randint(1,3)
print("comp choice ==", comp_ch)