import itertools

def print_table(headers, rows):
    # Calculate column widths
    col_widths = [max(len(str(item)) for item in col) for col in zip(headers, *rows)]
    # Print header
    header_row = " | ".join(f"{h:<{w}}" for h, w in zip(headers, col_widths))
    print(header_row)
    print("-" * len(header_row))
    # Print rows
    for row in rows:
        print(" | ".join(f"{str(item):<{w}}" for item, w in zip(row, col_widths)))
    print()

def verify_associative():
    print("Associative Law (AND): (A ∧ B) ∧ C = A ∧ (B ∧ C)")
    headers = ["A", "B", "C", "(A∧B)∧C", "A∧(B∧C)", "Equal?"]
    rows = []
    for A, B, C in itertools.product([True, False], repeat=3):
        left = (A and B) and C
        right = A and (B and C)
        rows.append([A, B, C, left, right, left == right])
    print_table(headers, rows)

    print("Associative Law (OR): (A ∨ B) ∨ C = A ∨ (B ∨ C)")
    headers = ["A", "B", "C", "(A∨B)∨C", "A∨(B∨C)", "Equal?"]
    rows = []
    for A, B, C in itertools.product([True, False], repeat=3):
        left = (A or B) or C
        right = A or (B or C)
        rows.append([A, B, C, left, right, left == right])
    print_table(headers, rows)

def verify_distributive():
    print("Distributive Law 1: A ∧ (B ∨ C) = (A ∧ B) ∨ (A ∧ C)")
    headers = ["A", "B", "C", "A∧(B∨C)", "(A∧B)∨(A∧C)", "Equal?"]
    rows = []
    for A, B, C in itertools.product([True, False], repeat=3):
        left = A and (B or C)
        right = (A and B) or (A and C)
        rows.append([A, B, C, left, right, left == right])
    print_table(headers, rows)

    print("Distributive Law 2: A ∨ (B ∧ C) = (A ∨ B) ∧ (A ∨ C)")
    headers = ["A", "B", "C", "A∨(B∧C)", "(A∨B)∧(A∨C)", "Equal?"]
    rows = []
    for A, B, C in itertools.product([True, False], repeat=3):
        left = A or (B and C)
        right = (A or B) and (A or C)
        rows.append([A, B, C, left, right, left == right])
    print_table(headers, rows)

def verify_demorgan():
    print("De Morgan's Law 1: ¬(A ∧ B) = ¬A ∨ ¬B")
    headers = ["A", "B", "¬(A∧B)", "¬A∨¬B", "Equal?"]
    rows = []
    for A, B in itertools.product([True, False], repeat=2):
        left = not (A and B)
        right = (not A) or (not B)
        rows.append([A, B, left, right, left == right])
    print_table(headers, rows)

    print("De Morgan's Law 2: ¬(A ∨ B) = ¬A ∧ ¬B")
    headers = ["A", "B", "¬(A∨B)", "¬A∧¬B", "Equal?"]
    rows = []
    for A, B in itertools.product([True, False], repeat=2):
        left = not (A or B)
        right = (not A) and (not B)
        rows.append([A, B, left, right, left == right])
    print_table(headers, rows)

if __name__ == "__main__":
    verify_associative()
    verify_distributive()
    verify_demorgan()
