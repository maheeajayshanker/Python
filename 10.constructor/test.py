class student:
    name="rahul"
    def __intit__(self):
        self.name="admin"
        print(self.name)
    def __intit__(self):
        self.name="user"
        print(self.name)

app=student()
print(app.name)
