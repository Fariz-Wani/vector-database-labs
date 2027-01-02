# DEBUGGING AND PYTHON PRACTICE
# Purpose: Understand employee data structures,
# list comprehensions, document generation and filtering.

# Import employee dataset
from employees import employees


# EXAMPLE 1: Inspect the dataset

# Display the dataset type
print("Dataset type:", type(employees))

# Display the total number of employees
print("Employee count:", len(employees))

# Display the first employee dictionary
print("\nFirst employee:")
print(employees[0])


# EXAMPLE 2: Access dictionary values

# Retrieve the first employee's name
print("\nFirst employee name:")
print(employees[0]["name"])

# Retrieve the first employee's experience
print("Experience:", employees[0]["experience"])


# EXAMPLE 3: List comprehension

# Extract all employee IDs
ids = [employee["id"] for employee in employees]

print("\nEmployee IDs:")
print(ids)


# EXAMPLE 4: Generate a descriptive document

# Select the first employee
employee = employees[0]

# Combine employee attributes using f-strings
document = (
    f"{employee['role']} with "
    f"{employee['experience']} years of experience."
)

print("\nGenerated document:")
print(document)


# EXAMPLE 5: Demonstrate zip() and enumerate()

# Extract employee names
names = [
    employee["name"] for employee in employees
]

# Extract employee experience
experience = [
    employee["experience"] for employee in employees
]

# Combine corresponding names and experience values
print("\nEmployee names and experience:")

for i, (name, years) in enumerate(zip(names, experience)):

    print(f"{i + 1}. {name}: {years} years")


# EXAMPLE 6: Filter employee records using Python

# Retrieve employees with at least 10 years of experience
senior_employees = [
    employee["name"]
    for employee in employees
    if employee["experience"] >= 10
]

print("\nEmployees with 10+ years experience:")
print(senior_employees)


# EXAMPLE 7: Inspect dictionary key-value pairs

# Retrieve the first employee dictionary
employee = employees[0]

# Iterate through its keys and values
print("\nEmployee attributes:")

for key, value in employee.items():

    print(key, ":", value)
