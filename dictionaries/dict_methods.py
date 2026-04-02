# Creating a dictionary
# keys are immutable in dictionaries, instead we can remove/delete the key and rename it
student = {
    "name": "Guru",
    "age": 22,
    "course": "Python"
}

# 1. get() - access value safely
print("Name:", student.get("name"))

# 2. keys() - get all keys
print("Keys:", student.keys())

# 3. values() - get all values
print("Values:", student.values())

print("Items:", student.items())

student.update({"age": 23, "city": "Hyderabad"})
print("After update:", student)

student.pop("course")
print("After pop:", student)

student.popitem()
print("After popitem:", student)

student.setdefault("grade", "A")
print("After setdefault:", student)

student.clear()
print("After clear:", student)
