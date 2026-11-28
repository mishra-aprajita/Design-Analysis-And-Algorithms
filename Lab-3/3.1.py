def solve_n_queens_backtracking(n):
    cols = set()
    diag1 = set()
    diag2 = set()
    placement = []

    def backtrack(row):
        if row == n:
            return True
        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            placement.append(col)

            if backtrack(row + 1):
                return True

            placement.pop()
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)
        return False

    lines = ["N Queens Backtracking Report", f"Board Size: {n}"]

    if backtrack(0):
        lines.append("Solution Found: Yes")
        lines.append("Board")
        for r in range(n):
            lines.append(" ".join("Q" if placement[r] == c else "." for c in range(n)))
        lines.append("Queen Positions")
        lines.append("Row Column")
        for r in range(n):
            lines.append(f"{r + 1} {placement[r] + 1}")
    else:
        lines.append("Solution Found: No")
        lines.append("No solution is possible")

    lines.append("Complexity: O(N!)")
    lines.append("Observation: Backtracking places queens row by row and removes unsafe choices")

    return "\n".join(lines)