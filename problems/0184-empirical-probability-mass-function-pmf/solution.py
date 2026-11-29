def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    # TODO: Implement the function
    if len(samples) ==0: 
        return []

    n = len(samples)
    samples = sorted(samples)
    res = []
    freq ={}
    for i in samples:
        freq[i] = freq.get(i,0) + 1

    for i in freq:
        res.append((i, freq[i]/n))

    return res