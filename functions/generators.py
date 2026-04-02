# used to save the memory
def numbers (): # Function that returns a list of numbers a normal function
    return [1, 2, 3]

print(numbers())

def numbers(): # Function that is a generator
    yield 1
    yield 2
    yield 3

gen = numbers ()

# print(gen)

print(next(gen))
print(next(gen))
print(next(gen))
