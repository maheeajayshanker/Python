def profile_update(profile_data):
    print("\n====================================")
    print("           UPDATE PROFILE")
    print("====================================")
    profile_id = int(input("Enter your profile ID: "))
    if profile_id not in profile_data:
        print("\nProfile not found!")
        return
    profile_list = profile_data[profile_id]
    print("\nWhat would you like to update?")
    print("1. Phone Number")
    print("2. Email")
    print("3. City")
    choice = input("\nEnter your choice: ")
    if choice == "1":
        profile_list[2] = input("Enter new phone number: ")
        print("\nPhone number updated successfully!")
    elif choice == "2":
        profile_list[3] = input("Enter new email: ")
        print("\nEmail updated successfully!")
    elif choice == "3":
        profile_list[4] = input("Enter new city: ")
        print("\nCity updated successfully!")
    else:
        print("\nInvalid choice!")
    print("------------------------------------")
