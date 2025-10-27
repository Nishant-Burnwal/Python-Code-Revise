name = "Nishant"
age = 25
greeting = f"Hello, my name is {name} and I am {age} years old."
print(greeting)

words = ["apple", "banana", "cherry"]
join_words = " & ".join(words)
print(f"Joined words: {join_words}")


s = "  Hello, World!  "
trimmed = s.strip() # strip leading and trailing whitespace
print(f"Trimmed string: '{trimmed}'")
s_upper = s.upper()
print(f"Uppercase string: '{s_upper}'")
parts = s.split(", ") # Splits returns a list
print(f"Split parts: {parts}") # strings_usage.py

s = "abcdef"
s_replaced = s.replace("b", "B")
print(f"Replaced string: '{s_replaced}'")
print(f"2:5= {s[2:5]}, -3: = {s[-3:]}, :3 = {s[:3]}")
