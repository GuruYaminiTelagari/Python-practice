def greet():
    print("Hello Students!")

# Function with Parameters
def greet_person(name):
    print("Hello", name)

# Function with Return Value
def add(a, b):
    return a + b

# Function with Default Parameter
def welcome(name="Guest"):
    print("Welcome", name)

def student_info(name, age, city="Unknown"):
    print("Name:", name)
    print("Age:", age)
    print("City:", city)

square = lambda x: x * x

# Recursion Function
def factorial(n):
    if n == 1:
        return 1
    else:
        return n * factorial(n - 1)


greet()

greet_person("Sreenath")

result = add(10, 5)
print("Addition Result:", result) 

welcome ()
welcome("Ram")

student_info("Arun", 22)
student_info("Divya", 21, "Chennai")

print("Square of 5:", square(5))

print("Factorial of 5:", factorial(5))