numbers = []

n = int(input("Enter how many numbers: "))

for i in range(n):
    num = int(input("Enter number: "))
    numbers.append(num)

print("Original List:", numbers)

# Ascending Order
numbers.sort()
print("Ascending Order:", numbers)

# Descending Order
numbers.sort(reverse=True)
print("Descending Order:", numbers)
