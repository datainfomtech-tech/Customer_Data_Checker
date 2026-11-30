customers = [
    {"name": "Rahul", "age": 25, "city": "Pune"},
    {"name": "Amit", "age": 17, "city": "Mumbai"},
    {"name": "", "age": 30, "city": "Pune"},
    {"name": "Sneha", "age": 22, "city": "Delhi"}
]

# Counters
valid_count = 0
invalid_count = 0

# Check each customer
for customer in customers:

    if customer["name"] == "" or customer["age"] < 18:
        print("Invalid customer:", customer)
        invalid_count += 1
    else:
        print("Valid customer:", customer)
        valid_count += 1

# Final summary
print("--------------------")
print("Total valid customers:", valid_count)
print("Total invalid customers:", invalid_count)