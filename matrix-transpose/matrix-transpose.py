import numpy as np

def matrix_transpose(A):
    """
    Return the transpose of matrix A (swap rows and columns).
    """
    # Write code here
    M = len(A)
    N = len(A[0])
    new_mat = np.zeros(shape=(N,M))
    for i in range(M):
        for j in range(N):
            new_mat[j,i] = A[i][j]

    return new_mat