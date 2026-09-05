import random

def insertion_sort_count(arr):
    arr = arr.copy()
    n = len(arr)
    comparisons = 0
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break
        arr[j + 1] = key
    return comparisons

def main():
    sizes = [10, 100, 1000, 10000]
    print(f"{'Size':<10}{'Worst Case':<15}{'Best Case':<12}{'Average Case':<15}")
    print("-" * 58)
    for n in sizes:
        worst = list(range(n, 0, -1))
        best = list(range(n))
        avg = list(range(n))
        random.shuffle(avg)

        worst_c = insertion_sort_count(worst)
        best_c = insertion_sort_count(best)
        avg_c = insertion_sort_count(avg)

        print(f"{n:<10}{worst_c:<15}{best_c:<12}{avg_c:<15}")

if __name__ == "__main__":
    main()