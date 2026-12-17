def profile_creation(profile_data):
    print("\n====================================")
    print("          CREATE NEW PROFILE")
    print("====================================")
    full_name = input("Enter your full name: ")
    phone_number = input("Enter your phone number: ")
    email_address = input("Enter your email: ")
    city = input("Enter your city: ")
    birth_year = int(input("Enter your birth year: "))
    profile_id = 1001 + len(profile_data)
    profile_list = [profile_id, full_name, phone_number, email_address, city, birth_year, "ACTIVE"]
    profile_data[profile_id] = profile_list
    print("\nProfile Created Successfully!")
    print("------------------------------------")
    print("Your Profile ID:", profile_id)
    print("------------------------------------")
