def transpose(matrix: list[list[float]]):

    m = len(matrix)
    n = len(matrix[0])

    res = [[0] * m for _ in range(n)]

    for i in range(m):
        for j in range(n):

            res[j][i] = matrix[i][j]

    return res

def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    means = []
    if mode == 'column':
        matrix = transpose(matrix)
    

    for i in range(len(matrix)):
        means.append(sum(matrix[i])/len(matrix[i]))
    return means