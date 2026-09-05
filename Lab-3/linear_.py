def linear_search(arr, target):
    comparisons = 0
    for i in range(len(arr)):
        comparisons += 1
        if arr[i] == target:
            return comparisons
    return comparisons

def main():
    sizes = [10, 100, 1000, 10000, 100000]
    print(f"{'Size':<10}{'Beginning':<12}{'Middle':<12}{'End':<12}{'Absent':<12}")
    print("-" * 58)
    for n in sizes:
        arr = list(range(n))
        beginning = linear_search(arr, arr[0])
        middle = linear_search(arr, arr[n // 2])
        end = linear_search(arr, arr[-1])
        absent = linear_search(arr, n)  # value not present
        print(f"{n:<10}{beginning:<12}{middle:<12}{end:<12}{absent:<12}")

if __name__ == "__main__":
    main()