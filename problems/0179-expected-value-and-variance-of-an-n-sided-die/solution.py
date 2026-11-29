def dice_statistics(n: int) -> tuple[float, float]:
    """
    Compute the expected value and variance of a fair n-sided die roll.

    Args:
        n (int): Number of sides of the die

    Returns:
        tuple: (expected_value, variance)
    """
    # Your code here
    exp = (n+1)/2
    var = 0
    for i in range(1, n+1):
        var = var + (exp-i)**2
    var = var/n

    return (exp, var)
