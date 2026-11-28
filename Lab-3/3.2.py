def main():
  n = int(input().strip())

  queens = [-1] * n
  cols = set()
  main_diags = set()  # row - col
  anti_diags = set()  # row + col

  def backtrack(row):
    if row == n:
      return True

    for col in range(n):
      d1 = row - col
      d2 = row + col

      if col in cols or d1 in main_diags or d2 in anti_diags:
        continue

      queens[row] = col
      cols.add(col)
      main_diags.add(d1)
      anti_diags.add(d2)

      if backtrack(row + 1):
        return True

      queens[row] = -1
      cols.remove(col)
      main_diags.remove(d1)
      anti_diags.remove(d2)

    return False

  found = backtrack(0)

  print("N Queens Backtracking Report")  #[span_6](start_span)[span_6](end_span)
  print(f"Board Size: {n}")  #[span_7](start_span)[span_7](end_span)
  print(f"Solution Found: {'Yes' if found else 'No'}")  #[span_8](start_span)[span_8](end_span)

  if found:
    print("Board")  #[span_9](start_span)[span_9](end_span)
    for col in queens:
      print("".join("Q" if c == col else "." for c in range(n)))  #[span_10](start_span)[span_10](end_span)[span_11](start_span)[span_11](end_span)

    print("Queen Positions")  #[span_12](start_span)[span_12](end_span)
    print("Row Column")  #[span_13](start_span)[span_13](end_span)
    for row_idx, col_idx in enumerate(queens, start=1):
      print(f"{row_idx} {col_idx + 1}")  #[span_14](start_span)[span_14](end_span)
  else:
    print("No solution is possible.")  #[span_15](start_span)[span_15](end_span)

  print("Complexity: O(N!)")  #[span_16](start_span)[span_16](end_span)
  print(
      "Observation: Backtracking places queens row by row and removes unsafe"
      " choices"
  )  #[span_17](start_span)[span_17](end_span)


if __name__ == "__main__":
  main()