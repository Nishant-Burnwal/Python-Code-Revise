# list comprehension.py
squares = [x**2 for x in range(10, 20)]
print(squares)

words = ["apple", "banana", "cherry"]
uppercase_words = [word.upper() for word in words]
print(uppercase_words)

# words starting with '<fist letter>'
a_for_apple= {word[0]: word for word in words}
print(a_for_apple)

# nested list comprehension
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in matrix for num in row]
print(flattened)