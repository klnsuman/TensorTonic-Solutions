# Decision Tree Practice Questions

These questions are designed to practice split selection, impurity calculations, and tree design using the same logic as the decision tree implementation.

Assume:
- The last column is the class label.
- Features are the preceding columns.
- Use either Gini impurity or entropy.
- For a split, compare weighted child impurity and compute information gain.

---

## 1. Entropy basics

Given labels:

```python
y = [0, 0, 1, 1]
```

Compute:
1. The entropy of `y`
2. The Gini impurity of `y`
3. Which is more impure?

---

## 2. Simple split check

Dataset:

```python
X = [
    [2.5, 0],
    [2.8, 0],
    [3.6, 1],
    [7.8, 1]
]
```

Interpretation:
- first column = feature 1
- second column = class label

Find the best threshold for feature 1 using:
1. Gini impurity
2. Entropy
3. Information gain

Write the root split condition.

---

## 3. Feature and threshold selection

Dataset:

```python
X = [
    [1.0, 1.0, 0],
    [1.2, 1.5, 0],
    [2.0, 1.2, 0],
    [4.0, 2.0, 1],
    [4.5, 2.1, 1],
    [5.0, 2.0, 1]
]
```

Question:
- Which feature should be used at the root node?
- What threshold should be used?
- Compute the information gain for the chosen split.

---

## 4. No useful split

Dataset:

```python
X = [
    [2.5, 1.0, 0],
    [2.5, 1.0, 0],
    [2.5, 1.0, 1],
    [2.5, 1.0, 1]
]
```

Question:
- Is there any valid split?
- Why or why not?
- What would the tree do in this situation?

---

## 5. Compare Gini vs entropy

Dataset:

```python
X = [
    [1.0, 0],
    [1.5, 0],
    [2.5, 1],
    [3.0, 1]
]
```

For the first split on feature 1:
- compute the parent impurity
- compute weighted child impurity
- compute information gain using Gini
- compute information gain using entropy
- compare which metric gives a larger gain

---

## 6. Design a 2-level tree

Dataset:

```python
X = [
    [1.0, 0.0, 0],
    [1.2, 0.1, 0],
    [1.5, 0.2, 0],
    [3.5, 0.2, 1],
    [3.8, 0.1, 1],
    [4.0, 0.0, 1]
]
```

Question:
- Design the first split
- Then design the next split for the resulting child node
- Draw the tree structure

---

## 7. Equal split on all features

Dataset:

```python
X = [
    [1.0, 1.0, 0],
    [1.1, 1.0, 0],
    [1.2, 1.0, 1],
    [1.3, 1.0, 1]
]
```

Question:
- Can the second feature be used to split?
- Is the first feature useful?
- Explain why the tree may not split further.

---

## 8. Multi-class challenge

Dataset:

```python
X = [
    [1.0, 0],
    [1.1, 0],
    [2.0, 1],
    [2.2, 1],
    [4.0, 2],
    [4.3, 2]
]
```

Question:
- Compute Gini impurity for the parent node
- Try a split on feature 1
- Which split gives the best reduction in impurity?

---

## 9. Fast challenge

Dataset:

```python
X = [
    [0.1, 0],
    [0.2, 0],
    [0.3, 0],
    [9.0, 1],
    [9.2, 1],
    [9.3, 1]
]
```

Question:
- What is the best first split?
- What is the information gain?
- Write the root node in decision tree form.

---

## 10. Open-ended design challenge

Dataset:

```python
X = [
    [2.0, 2.0, 0],
    [2.1, 1.8, 0],
    [2.2, 1.7, 0],
    [8.0, 7.0, 1],
    [8.5, 7.5, 1],
    [9.0, 7.8, 1]
]
```

Question:
- Design the tree manually
- State the first split condition
- State how the remaining nodes would look
- Explain your reasoning in terms of purity

---

## 11. Deep-ML Problem 20: Decision Tree Learning

This is the closest real-world decision-tree challenge from Deep-ML.

Problem idea:
- Input is a list of examples, where each example is a dictionary of attribute-value pairs.
- One attribute is the target label.
- Build a decision tree recursively using entropy and information gain.
- Choose the attribute with the highest information gain.
- Tie-break by attribute order in the list.
- If a leaf has equal class counts, pick the alphabetically smallest class.
- Process attribute values in sorted order for consistent output.

Example input:

```python
examples = [
    {'Outlook': 'Sunny', 'Wind': 'Weak', 'PlayTennis': 'No'},
    {'Outlook': 'Overcast', 'Wind': 'Strong', 'PlayTennis': 'Yes'},
    {'Outlook': 'Rain', 'Wind': 'Weak', 'PlayTennis': 'Yes'},
    {'Outlook': 'Sunny', 'Wind': 'Strong', 'PlayTennis': 'No'},
    {'Outlook': 'Overcast', 'Wind': 'Weak', 'PlayTennis': 'Yes'},
    {'Outlook': 'Rain', 'Wind': 'Strong', 'PlayTennis': 'No'},
    {'Outlook': 'Rain', 'Wind': 'Weak', 'PlayTennis': 'Yes'}
]
attributes = ['Outlook', 'Wind']
target_attr = 'PlayTennis'
```

Question:
- Build the root node of the tree.
- Which attribute should be chosen first?
- Why is it the best split?
- After the root split, explain what happens for each branch.

Expected conceptually:
- The root attribute is `Outlook`.
- Overcast leads to a pure `Yes` leaf.
- Sunny leads to pure `No`.
- Rain is still mixed, so recurse using the `Wind` attribute.

Final structure conceptually:

```python
{
    'Outlook': {
        'Overcast': 'Yes',
        'Rain': {
            'Wind': {
                'Strong': 'No',
                'Weak': 'Yes'
            }
        },
        'Sunny': 'No'
    }
}
```

Challenge:
- Write the function that builds this tree.
- Use entropy and information gain.
- Apply the tie-breaking and sorted-order rules exactly.

---

## Bonus challenge

Write a Python function `best_split(X, y, metric='gini')` that:
- tries every feature
- tries every candidate threshold
- computes impurity before and after the split
- returns the best feature index, threshold, and information gain

Use your function on any one of the questions above.

---

Tip:
- when there are no valid split points, return `None`
- if a feature has identical values in all rows, it cannot separate the classes
