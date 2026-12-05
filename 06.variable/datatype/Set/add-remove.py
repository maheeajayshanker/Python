# /add
languages = {"Python", "Java"}

languages.add("JavaScript")

print(languages)

# // {'JavaScript', 'Python', 'Java'}

languages.add("Python")

print(languages)

# // NameError: name 'languages' is not defined
# //update
languages = {"Python", "Java"}

languages.update(["JavaScript", "C++", "Go"])

print(languages)

# // {'Java', 'C++', 'Python', 'JavaScript', 'Go'}

##remove
numbers = {10, 20, 30, 40}

numbers.remove(30)

print(numbers)

# // {40, 10, 20}

numbers.remove(100)

# // KeyError

numbers = {10, 20, 30}

numbers.discard(20)
numbers.discard(100)

print(numbers)

numbers = {10, 20, 30, 40}

value = numbers.pop()

print("Removed:", value)

print("Remaining:", numbers)
