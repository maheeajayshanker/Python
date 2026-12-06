file = open("students.txt", "r")
data = file.read()
print(data)
file.close()

file = open("students.txt", "r")
data = file.read(5)
print(data)
file.close()


file = open("student.txt", "r")
line = file.readline()
print(line)
file.close()

# read multiple line

file = open("student.txt", "r")
print(file.readline())
print(file.readline())
print(file.readline())
file.close()

file = open("student.txt", "r")
lines = file.readlines()
print(lines)
file.close()