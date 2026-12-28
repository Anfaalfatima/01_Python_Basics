# Practice: Dictionaries and Sets

# 1. Dictionary creation and accessing values
client = {
    "name": "Apex Corp",
    "plan": "Pro",
    "monthly_fee": 299,
    "is_active": True
}
print(client["name"])               # accesses value using key
print(client.get("plan"))           # safely gets value without error

# 2. Updating and adding key-value pairs
client["monthly_fee"] = 499         # updates existing fee
client["country"] = "Pakistan"      # adds a new key-value pair
print(client.keys())                # prints all dictionary keys
print(client.values())              # prints all dictionary values

# 3. Set creation and duplicate removal
features = {"AI Agents", "Analytics", "API Access", "Analytics"}
print(features)                     # automatically removes duplicate 'Analytics'
print(len(features))                # counts unique items only

# 4. Set methods (add, remove, union)
features.add("Priority Support")    # adds a new unique feature
features.remove("API Access")       # removes an existing feature
print(features)

basic_tools = {"Dashboard", "Analytics"}
all_tools = features.union(basic_tools)   # combines unique items from both sets
print(all_tools)
