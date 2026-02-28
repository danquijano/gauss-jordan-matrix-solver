from fractions import Fraction

class LinearSystemModel:
    def __init__(self):
        self.steps = []

    # ===== UTILITY =====
    def record_matrix(self, A):
        for row in A:
            self.steps.append(
                "[ " + "  ".join(str(x) for x in row) + " ]"
            )
        self.steps.append("")

    # ===== ELEMENTARY OPERATIONS =====
    def swap_rows(self, A, i, j):
        A[i], A[j] = A[j], A[i]
        self.steps.append(f"Swap R{i+1} ↔ R{j+1}")
        self.record_matrix(A)

    def multiply_row(self, A, i, scalar):
        A[i] = [scalar * x for x in A[i]]
        self.steps.append(f"Multiply R{i+1} by {scalar}")
        self.record_matrix(A)

    def add_multiple_row(self, A, src, dest, scalar):
        A[dest] = [
            A[dest][k] + scalar * A[src][k]
            for k in range(len(A[0]))
        ]
        self.steps.append(
            f"Replace R{dest+1} → R{dest+1} + ({scalar})R{src+1}"
        )
        self.record_matrix(A)

    # ===== GAUSS-JORDAN =====
    def gauss_jordan(self, A):
        rows = len(A)
        cols = len(A[0])

        r = 0
        for c in range(cols - 1):
            if r >= rows:
                break

            if A[r][c] == 0:
                for i in range(r + 1, rows):
                    if A[i][c] != 0:
                        self.swap_rows(A, r, i)
                        break

            if A[r][c] == 0:
                continue

            pivot = A[r][c]
            self.multiply_row(A, r, Fraction(1, pivot))

            for i in range(rows):
                if i != r and A[i][c] != 0:
                    self.add_multiple_row(A, r, i, -A[i][c])

            r += 1

        return A

    # ===== CLASSIFICATION =====
    def classify_system(self, A):
        rows = len(A)
        cols = len(A[0])

        rank = 0
        for row in A:
            if any(row[j] != 0 for j in range(cols - 1)):
                rank += 1
            elif row[-1] != 0:
                return "Inconsistent system", None

        if rank == cols - 1:
            solution = {}
            for i in range(rank):
                solution[f"x{i+1}"] = A[i][-1]
            return "Consistent determined system", solution

        return "Consistent indeterminate system", None

    # ===== MAIN METHOD =====
    def solve(self, matrix):
        self.steps.clear()

        A = [[Fraction(x) for x in row] for row in matrix]

        self.steps.append("Step 1: Write the system in augmented matrix form")
        self.record_matrix(A)

        reduced = self.gauss_jordan(A)

        self.steps.append("Matrix in reduced row echelon form:")
        self.record_matrix(reduced)

        system_type, solution = self.classify_system(reduced)

        return self.steps, system_type, solution