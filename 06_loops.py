# Practice: Python Loops (while, for, range, break, continue, and pass)

# 1. While loop (Tracking monthly active users)
users = 1
while users <= 5:
    print("Active User:", users)
    users += 1            # increments user count by 1 to avoid infinite loop

# 2. Multiplication table using while loop (Pricing calculator)
plan_price = 99
months = 1
while months <= 5:
    print(plan_price, "x", months, "=", plan_price * months)
    months += 1           # moves to the next month

# 3. Break statement (Searching for a specific enterprise client)
client_id = 1
while client_id <= 10:
    if client_id == 4:
        print("Target Client Found at ID:", client_id)
        break             # stops the loop immediately once the client is found
    print("Checking Client ID:", client_id)
    client_id += 1

# 4. Continue statement (Skipping a cancelled subscription)
for sub_id in range(1, 6):
    if sub_id == 3:
        continue          # skips ID 3 and moves directly to the next iteration
    print("Processing Subscription:", sub_id)

# 5. For loop with a list (Iterating through SaaS features)
features = ["AI Chatbot", "Analytics Dashboard", "API Access"]
for item in features:
    print("Feature Included:", item)

# 6. Range function with step (Generating even server ports)
for port in range(8000, 8010, 2):
    print("Active Server Port:", port)

# 7. Pass statement (Placeholder for future automation logic)
for task in range(3):
    pass                  # keeps the loop empty without causing an error

print("All loop operations completed successfully!")
