def profile_display(profile_data):
    print("\n====================================")
    print("          PROFILE DETAILS")
    print("====================================")
    profile_id = int(input("Enter your profile ID: "))
    if profile_id not in profile_data:
        print("\nProfile not found!")
        return
    profile_dictionary = {
        "Profile ID": profile_data[profile_id][0],
        "Full Name": profile_data[profile_id][1],
        "Phone Number": profile_data[profile_id][2],
        "Email": profile_data[profile_id][3],
        "City": profile_data[profile_id][4],
        "Birth Year": profile_data[profile_id][5],
        "Status": profile_data[profile_id][6]
    }
    print("\n------------------------------------")
    for key, value in profile_dictionary.items():
        print(key + ":", value)
    print("------------------------------------")
