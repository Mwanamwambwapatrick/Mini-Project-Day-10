name = input("Name: ")
age = int(input("Age: "))

if age < 0:
    category = "Invalid age"
elif age <= 12:
    category = "Child"
elif age <= 19:
    category = "Teen"
elif age <= 59:
    category = "Adult"
else:
    category = "Senior"

print(f"Name: {name}\nAge: {age}\nCategory: {category}")
