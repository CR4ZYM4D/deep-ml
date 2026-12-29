
def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L
    """
    n = len(v)
    vL = 0
    LL = 0
    for i in range(n):
        vL += v[i] * L[i]
        LL += L[i] *L[i]
    factor = vL/LL

    for i in range(n):
        L[i] *= factor
        L[i] = round(L[i], 3)

    return L