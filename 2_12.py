class employee:
    def __init__(self, emp_id, emp_name, emp_salary, emp_dept):
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.emp_salary = emp_salary
        self.emp_dept = emp_dept

    def display(self):
        print("Employee id:", self.emp_id)
        print("Employee name:", self.emp_name)
        print("Employee salary:", self.emp_salary)
        print("Employee department:", self.emp_dept)
        print()

class employeemanagementsystem:
    def __init__(self):
        self.employeelist = []

    def add_employee(self, emp_id, emp_name, emp_salary, emp_dept):
        emp = employee(emp_id, emp_name, emp_salary, emp_dept)
        self.employeelist.append(emp)

    def display_employee(self):
        if not self.employeelist:
            print("No employees found.")
            return
        for emp in self.employeelist:
            emp.display()

    def find_employee(self, emp_id):
        for emp in self.employeelist:
            if emp.emp_id == emp_id:
                return emp
            return None

    def delete_employee(self, emp_id):
        for emp in self.employeelist:
            if emp.emp_id == emp_id:
                self.employeelist.remove(emp)
                print("Employee deleted successfully!")
                return
            print("Employee not found!")

    def main():
        system = employeemanagementsystem()

        while True:
            print("1. Add Employee")
            print("2. Display Employees")
            print("3. Find Employee")
            print("4. Delete Employee")
            print("5. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                emp_id = input("Enter employee id: ")
                emp_name = input("Enter employee name: ")
                emp_salary = float(input("Enter employee salary: "))
                emp_dept = input("Enter employee department: ")
                system.add_employee(emp_id, emp_name, emp_salary, emp_dept)
                print("Employee added successfully!")
            elif choice == "2":
                system.display_employee()
            elif choice == "3":
                emp_id = input("Enter employee id to find: ")
                emp = system.find_employee(emp_id)
                if emp:
                    emp.display()
                else:
                    print("Employee not found!")
            elif choice == "4":
                emp_id = input("Enter employee id to delete: ")
                system.delete_employee(emp_id)
            elif choice == "5":
                break
            else:
                print("Invalid choice! Please try again.")

