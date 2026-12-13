class Office:
    def office_info(self):
        print("Welcome to ABC Office")
        print("Office Timing: 9 AM to 6 PM")
class Employee(Office):
    def employee_info(self):
        name = input("Enter Employee Name: ")
        emp_id = int(input("Enter Employee ID: "))
        print("Employee Name:", name)
        print("Employee ID:", emp_id)

obj = Employee()
obj.office_info()
obj.employee_info()