import numpy as np

def gaussian_elimination(A, b):
    """
    Solves the system Ax = b using Gaussian Elimination with partial pivoting.
    
    :param A: Coefficient matrix
    :param b: Right-hand side vector
    :return: Solution vector x
    """
    b = b.reshape(b.shape[0],1)
    aug= np.hstack((A, b))
    n = len(A)
    d = len(aug[0])
    rank = 0
    for col in range(d):
        if rank == n:
            break
        pivot = max(range(rank, n) , key = lambda r: abs(aug[r][col]))
        if aug[pivot][col] == 0:
            continue
        aug[[rank, pivot]] = aug[[pivot, rank]]
        pivot_val = aug[rank][col]

        for r in range(rank+1, n):
            factor = aug[r][col] / pivot_val
            if abs(factor) ==0:
                continue
            aug[r] -= aug[rank]*factor
        rank+=1

    res = np.zeros(n, dtype=float)
    for i in range(n - 1, -1, -1):
        rhs = aug[i, -1] - np.dot(aug[i, i + 1 : n], res[i + 1 : n])
        res[i] = rhs / aug[i, i]

    return res

