import profileCreation
import profileDisplay
import profileSearch
import profileUpdate
import profileDelete
import profileStatus
import profileSummary
import userList
import calculateAge
import contactDetails

profile_data = {}

file_list = [
    "profileCreation.py", "profileDisplay.py", "profileSearch.py",
    "profileUpdate.py", "profileDelete.py", "profileStatus.py",
    "profileSummary.py", "userList.py", "calculateAge.py", "contactDetails.py"
]

print("\n==========================================")
print("       PYTHON PROFILE MANAGEMENT")
print("==========================================")
print("          Simple | Secure | Interactive")
print("==========================================")

for file_name in file_list:
    file = open(file_name, "r")
    file_data = file.read()
    file.close()

while True:
    print("\n==========================================")
    print("               MAIN MENU")
    print("==========================================")
    print("1. Create New Profile")
    print("2. Profile Details")
    print("3. Search Profile")
    print("4. Update Profile")
    print("5. Delete Profile")
    print("6. Profile Status")
    print("7. Profile Summary")
    print("8. View All Users")
    print("9. Calculate Age")
    print("10. Contact Details")
    print("11. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        profileCreation.profile_creation(profile_data)
    elif choice == "2":
        if len(profile_data) == 0:
            print("\nNo profiles have been created yet.")
        else:
            profileDisplay.profile_display(profile_data)
    elif choice == "3":
        if len(profile_data) == 0:
            print("\nNo profiles have been created yet.")
        else:
            profileSearch.profile_search(profile_data)
    elif choice == "4":
        if len(profile_data) == 0:
            print("\nNo profiles have been created yet.")
        else:
            profileUpdate.profile_update(profile_data)
    elif choice == "5":
        if len(profile_data) == 0:
            print("\nNo profiles have been created yet.")
        else:
            profileDelete.profile_delete(profile_data)
    elif choice == "6":
        if len(profile_data) == 0:
            print("\nNo profiles have been created yet.")
        else:
            profileStatus.profile_status(profile_data)
    elif choice == "7":
        if len(profile_data) == 0:
            print("\nNo profiles have been created yet.")
        else:
            profileSummary.profile_summary(profile_data)
    elif choice == "8":
        userList.user_list(profile_data)
    elif choice == "9":
        if len(profile_data) == 0:
            print("\nNo profiles have been created yet.")
        else:
            calculateAge.calculate_age(profile_data)
    elif choice == "10":
        if len(profile_data) == 0:
            print("\nNo profiles have been created yet.")
        else:
            contactDetails.contact_details(profile_data)
    elif choice == "11":
        print("\n==========================================")
        print("     THANK YOU FOR USING PROFILE SYSTEM")
        print("==========================================")
        print("             Have a nice day!")
        print("==========================================")
        break
    else:
        print("\nInvalid choice!")
        print("Please select a number from 1 to 11.")
