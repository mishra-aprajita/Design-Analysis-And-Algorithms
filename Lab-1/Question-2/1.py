def compare_search_algorithms(arr, target):

    def binary(arr, target):
        low = 0
        high = len(arr) - 1
        b_count = 0
        ans = -1

        while low <= high:
            mid = (low + high) // 2
            b_count += 1

            if arr[mid] == target:
                ans = mid
                high = mid - 1  # search left for first occurrence

            elif arr[mid] > target:
                high = mid - 1

            else:
                low = mid + 1

        return ans, b_count

    def linear(arr, target):
        l_count = 0

        for i in range(len(arr)):
            l_count += 1

            if arr[i] == target:
                return i, l_count

        return -1, l_count

    def count_occurrences(arr, target):
        first = -1
        last = -1

        # Find first occurrence
        low = 0
        high = len(arr) - 1

        while low <= high:
            mid = (low + high) // 2

            if arr[mid] == target:
                first = mid
                high = mid - 1

            elif arr[mid] > target:
                high = mid - 1

            else:
                low = mid + 1

        # Find last occurrence
        low = 0
        high = len(arr) - 1

        while low <= high:
            mid = (low + high) // 2

            if arr[mid] == target:
                last = mid
                low = mid + 1

            elif arr[mid] > target:
                high = mid - 1

            else:
                low = mid + 1

        if first == -1:
            return 0

        return last - first + 1

    l_index, l_count = linear(arr, target)
    b_index, b_count = binary(arr, target)
    occurrence = count_occurrences(arr, target)

    if l_count < b_count:
        better = "Linear Search"

    elif b_count < l_count:
        better = "Binary Search"

    else:
        better = "Both Equal"

    return [
        "Search Comparison Report",
        "Linear Search",
        f"Index: {l_index}",
        f"Comparisons: {l_count}",
        "Binary Search",
        f"Index: {b_index}",
        f"Comparisons: {b_count}",
        f"Target Occurrences: {occurrence}",
        f"Better Algorithm: {better}",
    ]


print(compare_search_algorithms([10, 20, 20, 20, 30, 40, 40, 50, 60, 70, 70, 70], 20))
