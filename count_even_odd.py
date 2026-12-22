n = int(input("Enter the range for which you want to know the count of even and add : "))

even = 0
odd = 0

for i in range(1, n + 1):
    if i % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1

print("Number of even numbers:", even)
print("Number of odd numbers:", odd)
print("Roll Number: 25331A05J4")