# ============================
#   ЛАБОРАТОРНА РОБОТА №4
#   Варіант 10 – Evgeniy
# ============================

import numpy as np
import time

# ===== ВПРАВА 1 =====
def task1_numpy(n: int) -> np.ndarray:
    a = np.zeros((n, n), dtype=int)
    a[np.arange(n), np.arange(n)] = np.arange(1, n + 1)
    return a

def task1_loop(n: int):
    a = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        a[i][i] = i + 1
    return a

# ===== ВПРАВА 2 =====
def task2_numpy(n: int) -> np.ndarray:
    a = np.zeros((n, n), dtype=int)
    r = np.arange(n).reshape(n, 1)
    c = np.arange(n).reshape(1, n)
    a[(r + c) % 2 == 0] = 1
    return a

def task2_loop(n: int):
    a = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if (i + j) % 2 == 0:
                a[i][j] = 1
    return a

# ===== ВПРАВА 3 =====
def task3(n, m, r, c):
    a = np.zeros((n, m), dtype=int)
    a[r] = 1
    a[:, c] = 1
    return a

# ===== ВПРАВА 4 =====
def task4(n, m):
    a = np.zeros((n, m), dtype=int)
    a[0] = np.arange(m)
    return a

# ===== ВПРАВА 6 =====
def task6(arr):
    arr = np.array(arr)
    arr[arr != 0] = -1
    return arr

# ===== ВПРАВА 8 =====
def task8(arr):
    arr = np.array(arr)
    n0 = np.sum(arr == 0)
    nn0 = np.sum(arr != 0)
    return n0, nn0

# ===== ВПРАВА 11 =====
def task11(n):
    a = np.ones((n, n), dtype=int)
    a[0] = 0
    a[-1] = 0
    a[:, 0] = 0
    a[:, -1] = 0
    return a

# ===== ВПРАВА 20 =====
def task20(arr):
    arr = np.array(arr, dtype=float)
    m = np.max(arr)
    arr[arr == m] = 0
    return arr

# ===== ВПРАВА 21 =====
def task21(n, m):
    a = np.random.randint(0, m+1, size=(n, n))
    maxv = np.max(a)
    b = a.copy()
    b[b == maxv] = -maxv
    return a, b

# ===== ЗАВДАННЯ 2 =====
def solve_system():
    A = np.array([
        [4, 1, 0, -1],
        [1, -3, 4, 0],
        [0, 3, -2, 4],
        [1, 0, 2, 4]
    ], dtype=float)

    B = np.array([-9, 7, 12, 12], dtype=float)

    x1 = np.linalg.inv(A) @ B
    x2 = np.linalg.solve(A, B)

    return x1, x2, np.allclose(x1, x2)

# ===== ЗАВДАННЯ 3 =====
def matrix_expr():
    A = np.array([
        [4, 2, 1],
        [3, -2, 0],
        [0, 1, 2]
    ], dtype=float)

    B = np.array([  ф
        [2, 0, 2],
        [5, -7, -2],
        [1, 0, -1]
    ], dtype=float)

    A2 = A @ A
    B2 = B @ B
    AB = A @ B

    expr = 3 * (A2 - B2) - 2 * AB
    return expr
