# Parent Class
class Office:
    def office_info(self):
        print("Office Name: ABC Technologies")
        print("Office Timing: 9 AM to 6 PM")

# Child Class 1
class Manager(Office):
    def manager_info(self):
        name = input("Enter Manager Name: ")
        print("Manager:", name)

# Child Class 2
class Employee(Office):
    def employee_info(self):
        name = input("Enter Employee Name: ")
        print("Employee:", name)

# Creating objects
m = Manager()
e = Employee()

print("Manager Details")
m.office_info()
m.manager_info()

print("\nEmployee Details")
e.office_info()
e.employee_info()