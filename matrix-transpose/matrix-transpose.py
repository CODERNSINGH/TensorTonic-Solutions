import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    


     n = len(A)
     m = len(A[0])

     new = [[0] * n for _ in range(m)]
    

     for i in range(n):
         
         for j in range(m):
             new[j][i] = A[i][j]

     return new