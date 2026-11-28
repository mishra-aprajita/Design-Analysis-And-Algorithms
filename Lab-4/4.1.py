def naive_pattern_matching_report(text, pattern):
    n = len(text)
    m = len(pattern)
    positions = []
    comparisons = 0

    for i in range(n - m + 1):
        j = 0
        while j < m:
            comparisons += 1  # every character comparison is counted
            if text[i + j] != pattern[j]:
                break
            j += 1
        if j == m:
            positions.append(i)

    if positions:
        pos_str = " ".join(str(p) for p in positions)
    else:
        pos_str = "None"

    lines = [
        "Naive Pattern Matching Report",
        f"Text Length: {n}",
        f"Pattern Length: {m}",
        f"Matching Positions: {pos_str}",
        f"Total Matches: {len(positions)}",
        f"Character Comparisons: {comparisons}",
        "Time Complexity: O(n*m)",
        "Observation: Naive pattern matching checks every possible starting position",
    ]
    return lines