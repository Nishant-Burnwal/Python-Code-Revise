add = lambda x, y: x + y
print(f"Added: {add(10, 5)}")

# maps and filters
numbers = [1, 2, 3, 4, 5, 6]
doubles = map(lambda x: x * 2, numbers)
print(doubles  )  # This will print a map object
print(f"Doubled: {list(doubles)}")

evens = filter(lambda x: x % 2 == 0, numbers)
print(evens)  # This will print a filter object
print(f"Evens: {list(evens)}")# lambda_app.py

people = [("John", 28), ("Jane", 32), ("Doe", 25)]
by_Age = sorted(people, key=lambda person: person[1]) 
print(f"Sorted by age: {by_Age}")