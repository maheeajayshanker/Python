def profile_search(profile_data):
    print("\n====================================")
    print("           SEARCH PROFILE")
    print("====================================")
    profile_id = int(input("Enter profile ID: "))
    found = False
    for number in profile_data:
        if number == profile_id:
            print("\nProfile Found!")
            print("------------------------------------")
            print("Profile ID:", profile_data[number][0])
            print("Full Name:", profile_data[number][1])
            print("City:", profile_data[number][4])
            print("Status:", profile_data[number][6])
            print("------------------------------------")
            found = True
    if not found:
        print("\nProfile not found!")
