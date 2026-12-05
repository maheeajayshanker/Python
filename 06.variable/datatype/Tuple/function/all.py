def info(**inputs):

    age = 10
    name = "mahee"
    package = [20, 1]

    years = [2020, 2021, 2022, 2023, 2024, 2025, 2026]

    school = years[0:4]
    graduation = years[4:7]

    if (inputs["age"] == age and
        inputs["name"] == name and
        inputs["package"] == package):

        print("Welcome to Python")
        print("School years are:", school)
        print("Graduation years are:", graduation)

    else:
        print("Invalid input")


info(age=10, name="mahee", package=[20, 1])
# ticket booking system
# food ordering
# blog
#readme.md //project name //motive and description//featurses(availabliltiy)//main.py