def student(name, age): # Positional arguments order matters
    print("Name:", name)
    print("Age:", age)
# student("Sreenath", 25)
student(25, "Sreenath") 

def student(name, age): # Keyword arguments order does not matter, you can specify the arguments in any order by using the name of the parameter
    print("Name:", name)
    print("Age:", age)
student(age=25, name="Sreenath")
        
        
def student(name, city="Chennai"): # Default parameter, if the caller does not provide a value for the city parameter, it will use the default value "Chennai"
    print("Name:", name)
    print("City:", city)
student("Ram")
student("Arun", "Mumbai")

def numbers(*nums): # Variable Arguments allows you to pass a variable number of non-keyword arguments to a function, it collects all the additional positional arguments into a tuple
    print(nums)
numbers(1, 2, 3, 4, 5) # You can pass any number of arguments to the function, and they will be collected into a tuple