import numpy as np

def batch_iterator(X, y=None, batch_size=64):
    # Your code here
    n = len(X)
    res = []
    for i in range(0, n, batch_size):
        arr = X[i: min(n, i+batch_size)]
        if y is not None:
            y_batch = y[i: min(n, i+batch_size)]
            arr = [arr, y_batch]
        res.append(arr)
    return res