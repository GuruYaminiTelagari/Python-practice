def student (name, age):# Positional arguments order matters
    print("Name:", name)
    print("Age:", age)

student("yamini", 25)
student(25, "yamini")

def student(name, age): # Keyword arguments order does not matter, you can specify the arguments in any orc
    print("Name:", name)
    print("Age:", age)

student(age=25, name="yamini")

def student(name, city="Chennai"): # Default parameter, if the caller does not provide a value for the city
    print("Name:", name)
    print(city)
student("yam")