class Office:
    def office_info(self):
        print("Office Name: ABC Technologies")
        print("Office Timing: 9 AM to 6 PM")

class Department(Office):
    def department_info(self):
        dept = input("Enter Department Name: ")
        print("Department:", dept)
class Employee(Department):
    def employee_info(self):
        name = input("Enter Employee Name: ")
        emp_id = int(input("Enter Employee ID: "))
        print("Employee Name:", name)
        print("Employee ID:", emp_id)
obj = Employee()
obj.office_info()
obj.department_info()
obj.employee_info()