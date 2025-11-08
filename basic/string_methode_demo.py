from sum_of_even_numbers import count

original = "Hello World"
lowered = original.lower()
print("lower case : ",lowered)

uppered = original.upper()
print("upper case : ",uppered)

messy= "python"
cleaned= messy.strip()
print("after strip:",cleaned)

text="java is powerful"
ubdated = text.replace("java", "python")
print("after replace:",ubdated)

sentence = "python is easy to learn"
words = sentence.split()
print("split result:",words)

text="learning python is  fun"
position = text.find("python")
print("found at index:", position)

heading = "welcome to python programming"
formatted=heading.title()
print("tittle case: ",formatted)

msg = "hello WORLD"
cleaned = msg.capitalize()
print("capitalize:", cleaned)


greeting = "Hello everyone"
print(greeting.startswith("Hello"))
print(greeting.startswith("Hi"))

print(greeting.endswith("everyone"))
print(greeting.endswith("Hello"))

sentence = "python is easy . python is powerful. python is popular."
count = sentence.count("python")
print("total count: ",count)

name = "python"
print(name.isalnum())
print(name.isalpha())
print(name.isnumeric())

code = "abc123"
print(code.isalnum())

value = "abc123"
print(value.isalnum())

words = ["pythone","is", "awesome"]
result = "".join(words)
print(result)

name = "python"
print(name.isalpha())

mixed = "python3"
print(mixed.isalpha())

num = "2025"
print(num.isdigit())

bad_input="year2025"
print(bad_input.isdigit())