import pandas as pd
import random

random.seed(42)

cities = [
    "Delhi", "Mumbai", "Bangalore",
    "Hyderabad", "Chennai",
    "Pune", "Kolkata"
]

genders = ["Male", "Female"]

customers = []

for i in range(1, 1001):
    age = random.randint(18, 65)
    income = random.randint(20000, 150000)
    spending = random.randint(1, 100)
    purchases = random.randint(1, 50)

    customers.append([
        i,
        age,
        random.choice(genders),
        income,
        spending,
        purchases,
        random.choice(cities)
    ])

df = pd.DataFrame(customers, columns=[
    "CustomerID",
    "Age",
    "Gender",
    "AnnualIncome",
    "SpendingScore",
    "Purchases",
    "City"
])

df.to_csv("Dataset/customers.csv", index=False)

print("Dataset created successfully!")