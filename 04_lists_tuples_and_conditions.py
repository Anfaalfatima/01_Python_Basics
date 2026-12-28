# Practice: Strings, Conditionals, Lists, and Tuples

# 1. String slicing and methods
brand = "nova ai software"
print(brand.upper())      # converts full text to uppercase
print(brand[0:4])         # slices the first 4 characters
print(brand.count("a"))   # counts occurrences of 'a'

# 2. Conditional statements (Plan checker)
budget = 499
if budget >= 499:
    print("Enterprise Plan Unlocked")
elif budget >= 99:
    print("Pro Plan Unlocked")
else:
    print("Free Plan Only")

# 3. List operations
prices = [299, 99, 499]
prices.append(199)        # adds 199 at the end
prices.sort()             # sorts prices from lowest to highest
print(prices)
print(len(prices))

# 4. Tuple methods
plans = ("Basic", "Pro", "Enterprise", "Pro")
print(plans.index("Enterprise"))   # finds index position
print(plans.count("Pro"))          # counts how many times 'Pro' appears


