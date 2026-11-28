def rabin_karp_matching_report(text, pattern):
    n = len(text)
    m = len(pattern)

    base = 256
    mod = 101

    pattern_hash = 0
    window_hash = 0
    h = pow(base, m - 1, mod)

    for i in range(m):
        pattern_hash = (base * pattern_hash + ord(pattern[i])) % mod
        window_hash = (base * window_hash + ord(text[i])) % mod

    positions = []
    hash_comparisons = 0
    character_comparisons = 0

    for i in range(n - m + 1):
        hash_comparisons += 1

        if pattern_hash == window_hash:
            j = 0

            while j < m:
                character_comparisons += 1

                if text[i + j] != pattern[j]:
                    break

                j += 1

            if j == m:
                positions.append(i)

        if i < n - m:
            window_hash = (
                base * (window_hash - ord(text[i]) * h)
                + ord(text[i + m])
            ) % mod

            if window_hash < 0:
                window_hash += mod

    matching_positions = ", ".join(map(str, positions)) if positions else "None"

    return [
        "Rabin Karp Matching Report",
        f"Text Length: {n}",
        f"Pattern Length: {m}",
        f"Base: {base}",
        f"Modulus: {mod}",
        f"Pattern Hash: {pattern_hash}",
        f"Positions: {matching_positions}",
        f"Hash Comparisons: {hash_comparisons}",
        f"Character Comparisons: {character_comparisons}",
        "Complexity:",
        "Average Case: O(n+m)",
        "Worst Case: O(n*m)",
        "Observation: Rabin-Karp uses rolling hash to reduce unnecessary character matching"
    ]