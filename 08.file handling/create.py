# ## create file
# file=open("data.txt","w")
# file.close()

##create and write
with open("example.txt", "w") as file:
    file.write("Hello, World!")

## apeend to existing file
with open("example.txt", "a") as file:
    file.write("\nThis is a new line.")

## write lines
students = [
    "Rahul\n",
    "Amit\n",
    "Priya\n"
]

file = open("students.txt", "w")

file.writelines(students)

file.close()
