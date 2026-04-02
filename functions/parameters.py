def modify_list(my_list): # Passing mutable objects as parameters   
    my_list.append(100)
numbers = [1, 2, 3]
print(numbers)
modify_list(numbers)
print(numbers)



def change_num(x): #  Passing immutable objects as parameters
    x = x + 5
    print("Inside:", x)
num = 10 # 
change_num(num)
print("Outside:", num)