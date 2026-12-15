# 1
d1 = {"apple": 3, "pear": 5}
print(d1)


# 2
def sum_values(d):
    total = 0
    for v in d.values():
        total += v
    return total


# 3
def has_key(d, key):
    if key in d:
        return "есть"
    return "нет"


# 4
def merge_dicts(d1, d2):
    res = {}
    for k, v in d1.items():
        res[k] = v
    for k, v in d2.items():
        res[k] = v
    return res


# 5
def max_value_key(d):
    best_key = None
    best_val = None
    for k, v in d.items():
        if best_val is None or v > best_val:
            best_val = v
            best_key = k
    return best_key