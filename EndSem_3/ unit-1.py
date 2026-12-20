n = int(input("Enter the value of n: "))

i = 0
j = 0
k = 0

while i <= n:
    j = 2
    while j <= n:
        k = k + n // 2
        j = j * 2
    i = i + 1

print("k =", k)



# Space Complexity:O(1), because only a fixed number of variables are used.

# Remember for exams:
# - i = i + 1 → O(n)
# - j = j * 2 → (O(log n))
# - Nested loops → Multiply complexities.