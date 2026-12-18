from itertools import combinations
def interaction_features(X: list) -> list:
    """
    Returns original features followed by unique pairwise products.
    """
    out = []
    for row in X:
        prod = [a*b for a ,b in combinations(row,2)]
        out.append(row+prod)
    return out