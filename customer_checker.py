customers = [
    {"name": "Rahul", "age": 25, "city": "Pune"},
    {"name": "Amit", "age": 17, "city": "Mumbai"},
    {"name": "", "age": 30, "city": "Nagpur"},
    {"name": "Sneha", "age": 22, "city": "Pune"}
]

for customer in customers:

    if customer["name"] == "":
        print("Invalid customer: Name is missing")

    elif customer["age"] < 18:
        print("Invalid customer: Age is below 18")

    else:
        print("Valid customer:", customer["name"])