def profile_summary(profile_data):
    print("\n====================================")
    print("          PROFILE SUMMARY")
    print("====================================")
    profile_id = int(input("Enter your profile ID: "))
    if profile_id not in profile_data:
        print("\nProfile not found!")
        return
    profile_list = profile_data[profile_id]
    profile_details = (profile_list[0], profile_list[1], profile_list[4], profile_list[6])
    print("\n------------------------------------")
    print("Profile ID:", profile_details[0])
    print("Name:", profile_details[1])
    print("City:", profile_details[2])
    print("Status:", profile_details[3])
    print("------------------------------------")
