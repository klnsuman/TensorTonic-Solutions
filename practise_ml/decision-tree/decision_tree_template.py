import math


def entropy(labels):
    # TODO: complete this function
    pass


def gini(labels):
    # TODO: complete this function
    pass


def weighted_impurity(left_labels, right_labels, metric="gini"):
    # TODO: compute weighted impurity after a split
    pass


def information_gain(parent_labels, left_labels, right_labels, metric="gini"):
    # TODO: parent impurity - weighted child impurity
    pass


def best_split(X, y, metric="gini"):
    # TODO:
    # 1. iterate over all features
    # 2. try candidate thresholds from feature values
    # 3. split rows into left/right groups
    # 4. compute information gain
    # 5. return best feature index, threshold, and gain
    pass


# Example challenge dataset
X = [
    [2.5, 1.0],
    [2.8, 1.0],
    [3.6, 1.0],
    [7.8, 1.0]
]
y = [0, 0, 1, 1]

# Try to solve this tomorrow:
# print(best_split(X, y, metric='gini'))
# print(best_split(X, y, metric='entropy'))
