"""
File 03: Strings, Escape Sequences & User Input
Covering: input(), string concatenation, newline (\n), tab (\t), and len().
"""

# 1. Escape Sequences (\n for new line, \t for tab space)
print("Welcome to Python!\n\t1. Learn Basics\n\t2. Build Projects")

# 2. String Spacing & Length Calculation
first_name = "Anfaal"
last_name = "Developer"
full_name = first_name + " " + last_name   # Darmiyan mein space

print("Full Title:", full_name)
print("Total Characters (Length):", len(full_name))

# 3. User Input with Type Casting
user_city = input("Enter your city: ")
target_clients = int(input("Enter target clients: "))
print("City:", user_city, "| Target:", target_clients)
