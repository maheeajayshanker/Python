class Members:
    name = "Mahee"
    age = 21
    address = ["gorakhpur", "ghaziabad"]
    details = {
        "college": "ABES EC",
        "pincode": 236001
    }

    def __init__(self, name):
        self.name = name

        if self.name == "user":
            print("hello")
        elif self.name == "mahee":
            print("world")
        else:
            print("Constructor executed")
            print("Name:", self.name)


app = Members("admin")

print("Name:", app.name)
print("Details:", app.details)
print("Age:", app.age)
print("Address:", app.address)