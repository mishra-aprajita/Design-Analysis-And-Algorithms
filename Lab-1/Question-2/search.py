from collections import Counter

arr = [10, 20, 20, 20, 30, 40, 40, 50, 60, 70, 70, 70, 70]
counts = Counter(arr)

for num, count in counts.items():
    print(f"Number {num} appears {count} time(s)")