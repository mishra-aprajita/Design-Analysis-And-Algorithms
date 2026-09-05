def binary_search(arr, target):
    comparisons = 0
    low, high = 0, len(arr) - 1
    while low <= high:
        comparisons += 1
        mid = (low + high) // 2
        if arr[mid] == target:
            return comparisons
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return comparisons

def main():
    sizes = [10, 100, 1000, 10000, 100000]
    print(f"{'Size':<10}{'Beginning':<12}{'Quarter':<12}{'End':<12}{'Absent':<12}")
    print("-" * 58)
    for n in sizes:
        arr = list(range(n))
        beginning = binary_search(arr, arr[0])
        quarter = binary_search(arr, arr[n // 4])
        end = binary_search(arr, arr[-1])
        absent = binary_search(arr, n)  # value not present
        print(f"{n:<10}{beginning:<12}{quarter:<12}{end:<12}{absent:<12}")

if __name__ == "__main__":
    main()