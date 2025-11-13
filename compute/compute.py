import math
from typing import List


def matmul(A: list[list[float]], B: list[list[float]]) -> List[list[float]]: #multipliziert zwei Matrizen
    """
    Multipliziert zwei Matrizen A und B.
    :param A: Erste Matrix (Liste von Listen)
    :param B: Zweite Matrix (Liste von Listen)
    :return: Ergebnis-Matrix
    :raises ValueError: Wenn die Dimensionen nicht passen
    """
    # Prüfen, ob Dimensionen passen
    if len(A[0]) != len(B):
        raise ValueError("Matrixdimensionen passen nicht für Multiplikation")

    # Ergebnis-Matrix mit Nullen anlegen
    result = [[0.0 for _ in range(len(B[0]))] for _ in range(len(A))]

    # Matrixmultiplikation
    for i in range(len(A)):           # Zeilen von A
        for j in range(len(B[0])):    # Spalten von B
            for k in range(len(B)):   # Spalten von A / Zeilen von B
                result[i][j] += A[i][k] * B[k][j]
    return result


def transpose(M: list[list[float]]) -> list[list[float]]: #dreht Zeilen und Spalten um
    """
    Transponiert eine Matrix (Zeilen <-> Spalten).
    :param M: Eingabematrix
    :return: Transponierte Matrix
    :raises ValueError: Wenn Matrix leer oder unregelmäßig ist
    """
    if len(M) == 0 or any(len(row) != len(M[0]) for row in M):
        raise ValueError("Matrix ist leer oder unregelmäßig")

    rows, cols = len(M), len(M[0])
    result = [[M[r][c] for r in range(rows)] for c in range(cols)]
    return result


def rot_2D(angle: float) -> list[list[float]]: #baut eine Rotationsmatrix für 2D-Drehungen
    """
    Erzeugt eine 2D-Rotationsmatrix für einen gegebenen Winkel (in Grad).
    :param angle: Winkel in Grad
    :return: 2x2-Rotationsmatrix
    """
    theta = math.radians(angle)  # Grad → Bogenmaß
    cos_t = math.cos(theta)
    sin_t = math.sin(theta)
    return [[cos_t, -sin_t],
            [sin_t,  cos_t]]



if __name__ == "__main__":
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]

    print("A * B =", matmul(A, B))
    print("Transpose A =", transpose(A))
    print("Rotation 90° =", rot_2D(90))
