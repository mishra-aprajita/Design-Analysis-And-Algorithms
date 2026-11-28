def kmp_pattern_matching_report(text, pattern):
    n = len(text)
    m = len(pattern)

    lps = [0] * m
    length = 0
    i = 1

    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    positions = []
    comparisons = 0
    i = 0
    j = 0

    while i < n:
        comparisons += 1

        if text[i] == pattern[j]:
            i += 1
            j += 1

        if j == m:
            positions.append(i - j)
            j = lps[j - 1]

        elif i < n and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    matching_positions = ", ".join(map(str, positions)) if positions else "None"
    lps_array = " ".join(map(str, lps))

    return [
        "KMP Pattern Matching Report",
        f"Text Length: {n}",
        f"Pattern Length: {m}",
        f"LPS Array: {lps_array}",
        f"Matching Positions: {matching_positions}",
        f"Total Matches: {len(positions)}",
        f"Character Comparisons: {comparisons}",
        "Time Complexity: O(n+m)",
        "Observation: KMP uses the LPS array to avoid unnecessary character comparisons"
    ]