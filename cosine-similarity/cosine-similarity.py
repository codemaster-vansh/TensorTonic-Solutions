import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    vec_a = np.array(a)
    vec_b = np.array(b)

    norm_product = np.linalg.norm(vec_a) * np.linalg.norm(vec_b)

    if norm_product == 0:
        return 0.0

    return float(np.dot(vec_a, vec_b) / norm_product)