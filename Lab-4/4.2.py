def naive_pattern_matching_report(text, pattern):
    n = len(text)
    m = len(pattern)

    positions = []
    comparisons = 0

    for i in range(n - m + 1):
        j = 0

        while j < m:
            comparisons += 1

            if text[i + j] != pattern[j]:
                break

            j += 1

        if j == m:
            positions.append(i)

    if len(positions) == 0:
        matching_positions = "None"
    else:
        matching_positions = ", ".join(map(str, positions))

    return [
        "Naive Pattern Matching Report",
        f"Text Length: {n}",
        f"Pattern Length: {m}",
        f"Matching Positions: {matching_positions}",
        f"Total Matches: {len(positions)}",
        f"Character Comparisons: {comparisons}",
        "Time Complexity: O(n*m)",
        "Observation: Naive pattern matching checks every possible starting position"
    ]