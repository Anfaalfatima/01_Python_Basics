"""
File 02: Operators & Type Conversion
Covering: Arithmetic, Relational, Assignment, Logical operators, and Type Casting.
"""

# 1. Arithmetic Operators (+, -, *, /, //, %, **)
num1 = 17
num2 = 5
print("Addition:", num1 + num2)
print("Normal Division (/):", num1 / num2)     # 3.4
print("Floor Division (//):", num1 // num2)   # 3 (bina point ke)
print("Remainder (%):", num1 % num2)          # 2

# 2. Assignment Operators (=, +=, -=, *=)
wallet = 1000
wallet += 500   # 1500
wallet -= 200   # 1300
print("Updated Wallet:", wallet)

# 3. Relational & Logical Operators (==, !=, >, and, or, not)
has_skills = True
has_laptop = True
print("Is 17 greater than 5?:", num1 > num2)
print("Ready to code?:", has_skills and has_laptop)

# 4. Type Conversion ("2" ko integer banana)
str_num = "2"
converted_num = int(str_num)
print("Converted sum:", converted_num + 8)
