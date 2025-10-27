# basics
x = 42
pi = 3.14159
name = "Nishant"
is_ready = True

def fruit_index():
    # eumerate & loop
    fruits = ["apple", "banana", "cherry"]
    for index, fruit in enumerate(fruits):
        print(f"Fruit {index + 1}: {fruit}")
        
fruit_index()

"""
Code to illustrate the use of zip in a for loop.
"""

names = ["a", "b"]
ages = [21, 22]

def zip_example():
    for n, a in zip(names, ages):
        print(f"{n} is {a} years old.")
        
zip_example()