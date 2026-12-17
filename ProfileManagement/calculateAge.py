def calculate_age(profile_data):
    print("\n====================================")
    print("            AGE CALCULATOR")
    print("====================================")
    profile_id = int(input("Enter your profile ID: "))
    if profile_id not in profile_data:
        print("\nProfile not found!")
        return
    profile_list = profile_data[profile_id]
    profile_details = (profile_list[1], profile_list[5])
    current_year = 2026
    age = current_year - profile_details[1]
    print("\n====================================")
    print("          AGE INFORMATION")
    print("====================================")
    print("Name:", profile_details[0])
    print("Birth Year:", profile_details[1])
    print("Current Year:", current_year)
    print("Age:", age)
    print("====================================")
