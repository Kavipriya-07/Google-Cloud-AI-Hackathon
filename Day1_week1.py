name = input("Enter student name: ")

python = int(input("Enter Python marks: "))
logic = int(input("Enter Logic marks: "))
data = int(input("Enter Data Literacy marks: "))

total = python + logic + data
average = total / 3

print("\n--- Baseline Assessment ---")
print("Student Name:", name)
print("Total Marks:", total)
print("Average Score:", round(average, 2))

if average >= 75:
    print("Performance: Good")
elif average >= 50:
    print("Performance: Average")
else:
    print("Performance: Needs Improvement")
