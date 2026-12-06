import math

print(math.sqrt(25))
print(math.pow(2, 3))
print(math.pi)

# 5.0
# 8.0
# 3.141592653589793


import random

number = random.randint(1, 100)

print(number)


##OS
import os

print(os.getcwd())
print(os.listdir())

# show single file
path=os.listdir()
print(path[0])

from datetime import datetime

now = datetime.now()

print(now)

##JSON
import json

student = {
    "name": "Rohit",
    "year": 2026
}

data = json.dumps(student)

print(data)
