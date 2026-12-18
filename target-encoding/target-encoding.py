from collections import defaultdict
def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    # Write code here
    d = defaultdict(list)
    for c,t in zip(categories,targets):
        print(c,t)
        d[c].append(t)
    for c in d:
        print(c,sum(d[c])/len(d[c]))
        d[c] = sum(d[c])/len(d[c])
    #pass
    print(d)
    out = []
    for c in categories:
        out.append(d[c]) 
    print(out)
    return out