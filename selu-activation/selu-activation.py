import math

def selu(x: list) -> list:
    """
    Returns SELU values. Rounding to four decimal places is optional.
    """
    # Write code here
    X = np.asarray(x)

    X1 = np.where(X > 0, 1.0507 * X, 1.0507 * 1.6733 * (np.exp(X) - 1))

    return X1