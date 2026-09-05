import random

def bubble_sort_count(arr):
    arr = arr.copy()
    n = len(arr)
    comparisons = 0
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return comparisons

def main():
    random.seed(42)   # <-- ye line add karo, fixed random seed
    sizes = [10, 100, 1000, 10000]
    print(f"{'Size':<10}{'Worst Case':<15}{'Best Case':<12}{'Average Case':<15}")
    print("-" * 58)
    for n in sizes:
        worst = list(range(n, 0, -1))
        best = list(range(n))
        avg = list(range(n))
        random.shuffle(avg)

        worst_c = bubble_sort_count(worst)
        best_c = bubble_sort_count(best)
        avg_c = bubble_sort_count(avg)

        print(f"{n:<10}{worst_c:<15}{best_c:<12}{avg_c:<15}")

if __name__ == "__main__":
    main()
    