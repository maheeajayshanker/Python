def profile_delete(profile_data):
    print("\n====================================")
    print("           DELETE PROFILE")
    print("====================================")
    profile_id = int(input("Enter your profile ID: "))
    if profile_id not in profile_data:
        print("\nProfile not found!")
        return
    print("\nProfile Found!")
    print("Name:", profile_data[profile_id][1])
    confirmation = input("Are you sure you want to delete this profile? (yes/no): ")
    if confirmation.lower() == "yes":
        del profile_data[profile_id]
        print("\nProfile deleted successfully!")
    else:
        print("\nProfile deletion cancelled.")
