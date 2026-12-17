def user_list(profile_data):
    print("\n====================================")
    print("           REGISTERED USERS")
    print("====================================")
    user_set = set()
    for profile_id in profile_data:
        user_set.add(profile_data[profile_id][1])
    if len(user_set) == 0:
        print("No profiles registered.")
    else:
        print("\nRegistered Users:")
        print("------------------------------------")
        for user_name in user_set:
            print("-", user_name)
        print("------------------------------------")
        print("Total Users:", len(user_set))
