num = int(input("Enter a number: "))

if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

print("\nMultiplication Table:")

for i in range(1, 11):
    print(num, "x", i, "=", num * i)

print("\nNumbers from 1 to 5:")

for i in range(1, 6):
    print(i)
