def profile_status(profile_data):
    print("\n====================================")
    print("           PROFILE STATUS")
    print("====================================")
    profile_id = int(input("Enter your profile ID: "))
    active_profiles = set()
    for number in profile_data:
        if profile_data[number][6] == "ACTIVE":
            active_profiles.add(number)
    if profile_id in active_profiles:
        print("\nProfile Found!")
        print("------------------------------------")
        print("Profile ID:", profile_id)
        print("Profile Holder:", profile_data[profile_id][1])
        print("Status: ACTIVE")
        print("------------------------------------")
    else:
        print("\nProfile not found!")
        print("Status: INACTIVE")
