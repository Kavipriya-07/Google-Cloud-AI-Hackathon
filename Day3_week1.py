name = input("Enter your name: ")
age = int(input("Enter your age: "))
department = input("Enter department: ")

python = float(input("Enter Python marks: "))
maths = float(input("Enter Mathematics marks: "))
science = float(input("Enter Science marks: "))

total = python + maths + science
average = total / 3

print("\n--- Student Details ---")
print("Name:", name)
print("Age:", age)
print("Department:", department)
print("Total Marks:", total)
print("Average Marks:", round(average, 2))
