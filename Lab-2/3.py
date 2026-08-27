def bubble_sort(arr):
    a = arr[:]
    n = len(a)
    comparisons = 0
    swaps = 0

    for i in range(n - 1):
        swapped = False

        for j in range(n - i - 1):
            comparisons += 1

            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
                swapped = True

        if not swapped:
            break

    return a, comparisons, swaps


def insertion_sort(arr):
    a = arr[:]
    n = len(a)
    comparisons = 0
    shifts = 0

    for i in range(1, n):
        key = a[i]
        j = i - 1

        while j >= 0:
            comparisons += 1

            if a[j] > key:
                a[j + 1] = a[j]
                shifts += 1
                j -= 1
            else:
                break

        a[j + 1] = key

    return a, comparisons, shifts


def print_dataset(data, name):
    bubble_sorted, bubble_comparisons, bubble_swaps = bubble_sort(data)
    insertion_sorted, insertion_comparisons, insertion_shifts = insertion_sort(data)

    print(name)

    print("Bubble Sorted:", *bubble_sorted)
    print("Bubble Comparisons:", bubble_comparisons)
    print("Bubble Swaps:", bubble_swaps)

    print("Insertion Sorted:", *insertion_sorted)
    print("Insertion Comparisons:", insertion_comparisons)
    print("Insertion Shifts:", insertion_shifts)

    if bubble_comparisons < insertion_comparisons:
        better = "Bubble Sort"
    elif insertion_comparisons < bubble_comparisons:
        better = "Insertion Sort"
    else:
        better = "Both Equal"

    print("Better Algorithm:", better)


def compare_bubble_insertion(random_data, sorted_data, reverse_data):

    print("Sorting Performance Report")
    print()

    print_dataset(random_data, "Random Dataset")
    print()

    print_dataset(sorted_data, "Sorted Dataset")
    print()

    print_dataset(reverse_data, "Reverse Dataset")


# Input
n = int(input())

random_data = list(map(int, input().split()))
sorted_data = list(map(int, input().split()))
reverse_data = list(map(int, input().split()))

compare_bubble_insertion(random_data, sorted_data, reverse_data)