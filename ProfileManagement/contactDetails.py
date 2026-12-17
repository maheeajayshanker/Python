def contact_details(profile_data):
    print("\n====================================")
    print("          CONTACT DETAILS")
    print("====================================")
    profile_id = int(input("Enter your profile ID: "))
    if profile_id not in profile_data:
        print("\nProfile not found!")
        return
    profile_list = profile_data[profile_id]
    contact_list = [profile_list[2], profile_list[3], profile_list[4]]
    contact_names = ["Phone Number", "Email", "City"]
    index = 0
    while index < len(contact_list):
        print(contact_names[index] + ":", contact_list[index])
        index += 1
    print("------------------------------------")
