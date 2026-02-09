import numpy as np

def input_matrix(name):
    rows = int(input(f"Enter number of rows for Matrix {name}: "))
    cols = int(input(f"Enter number of columns for Matrix {name}: "))
    print(f"Enter elements for Matrix {name} row-wise:")

    matrix = []
    for i in range(rows):
        row = list(map(float, input(f"Row {i+1}: ").split()))
        matrix.append(row)

    return np.array(matrix)

def print_matrix(title, matrix):
    print(f"\n{title}:")
    print(matrix)

# Main Program
print("=== MATRIX OPERATIONS TOOL ===")

A = input_matrix("A")
B = input_matrix("B")

while True:
    print("""
Choose an operation:
1. Addition (A + B)
2. Subtraction (A - B)
3. Multiplication (A x B)
4. Transpose of A
5. Determinant of A
6. Exit
""")

    choice = int(input("Enter your choice: "))

    try:
        if choice == 1:
            result = A + B
            print_matrix("Addition Result", result)

        elif choice == 2:
            result = A - B
            print_matrix("Subtraction Result", result)

        elif choice == 3:
            result = np.dot(A, B)
            print_matrix("Multiplication Result", result)

        elif choice == 4:
            result = A.T
            print_matrix("Transpose of Matrix A", result)

        elif choice == 5:
            det = np.linalg.det(A)
            print(f"\nDeterminant of Matrix A: {det}")

        elif choice == 6:
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Try again.")

    except Exception as e:
        print("Error:", e)