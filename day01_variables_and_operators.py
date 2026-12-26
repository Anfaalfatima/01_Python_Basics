"""
File 01: Variables, Data Types & Comments
Covering: Print separation, basic data types (int, float, str, bool, None), and case sensitivity.
"""

# 1. Variables & Basic Data Types
user_name = "Anfaal"          # String (str)
age = 17                      # Integer (int)
subscription_fee = 499.99     # Float (float)
is_active = True              # Boolean (bool)
middle_name = None            # NoneType (khali value dikhane ke liye)

# 2. Print with Comma Separation
print("User:", user_name, "| Age:", age, "| Active:", is_active)

# 3. Checking Data Types
print("Type of fee:", type(subscription_fee))
print("Type of middle_name:", type(middle_name))

# 4. Case Sensitivity ('a' aur 'A' alag variables hain)
plan = "Basic"
Plan = "Enterprise"
print("Small p:", plan, "| Capital P:", Plan)
