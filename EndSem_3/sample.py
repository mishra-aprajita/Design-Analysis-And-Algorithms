# 1. O(1) – Constant Time Complexity
n = int(input("Enter n: "))

print(n)

# 2. O(n) – Linear Time Complexity
n = int(input("Enter n: "))

for i in range(n):
    print(i)

# 3. O(log n) – Logarithmic Time Complexity
n = int(input("Enter n: "))

i = 1
while i < n:
    print(i)
    i = i * 2

# 4. O(n²) – Quadratic Time Complexity
n = int(input("Enter n: "))

for i in range(n):
    for j in range(n):
        print(i, j)

# 5. O(n³) – Cubic Time Complexity
n = int(input("Enter n: "))

for i in range(n):
    for j in range(n):
        for k in range(n):
            print(i, j, k)

# 6. O(n log n) – Linearithmic Time Complexity
n = int(input("Enter n: "))

for i in range(n):
    j = 1
    while j < n:
        print(i, j)
        j = j * 2

# 7.O(log² n) – Log-Squared Time Complexity
n = int(input("Enter n: "))

i = 1
while i < n:
    j = 1
    while j < n:
        print(i, j)
        j = j * 2
    i = i * 2
