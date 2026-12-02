#Employee code based on oop concept
class Employee:
    def __init__(self,emp_id, emp_name, emp_salary,emp_dept):
        self.emp_id=emp_id
        self.emp_name=emp_name
        self.emp_salary=emp_salary
        self.emp_dept=emp_dept
        
    def display(self):
        print("employee id: ",self.emp_id)
        print("employee name: ", self.emp_name)
        print("employee salary: ", self.emp_salary)
        print("employee department: ", self.emp_dept)
        
class EmployeeMgtSystem:
    def __init__(self):
        self.EmployeeList=[]
        
    def addEmployee(self,emp_id, emp_name,emp_salary,emp_dept):
        employee=Employee(emp_id,emp_name,emp_salary,emp_dept)
        self.EmployeeList.append(employee)
        print("Employee added Successfully")
        
    def display_Employees(self):
        if not self.EmployeeList:
            print("No Employee records found!")
            return
        for employee in self.EmployeeList:
            employee.display()

    def find_Employee(self, emp_id):
        for employee in self.EmployeeList:
            if employee.emp_id == emp_id:
                return employee
        return None

    def delete_Employee(self, emp_id):
        for employee in self.EmployeeList:
            if employee.emp_id == emp_id:
                self.EmployeeList.remove(employee)
                print("Employee deleted successfully!")
                return
        print("Employee not found!")
        

def main():
    system = EmployeeMgtSystem()
    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Employee")
        print("2. Find Employee")
        print("3. Delete Employee")
        print("4. Display All Employees")
        print("5. Exit")

        choice = int(input("Enter your choice: "))
        if choice == 1:
            emp_id = int(input("Enter Employee ID: "))
            emp_name = input("Enter Employee Name: ")
            emp_salary=int(input("Enter employee salary: "))
            emp_dept = input("Enter Department: ")
            system.addEmployee(emp_id, emp_name, emp_salary, emp_dept)
        elif choice == 2:
            emp_id = int(input("Enter Employee ID to find: "))
            employee = system.find_Employee(emp_id)
            if employee:
                employee.display()
            else:
                print("Employee not found!")
        elif choice == 3:
            emp_id = int(input("Enter Employee ID to delete: "))
            system.delete_Employee(emp_id)
        elif choice == 4:
            system.display_Employees()
        elif choice == 5:
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()