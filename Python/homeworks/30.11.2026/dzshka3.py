# 1
def min_index(arr):
  return arr.index(min(arr))


# 2
def sort_numbers_str(s):
  return " ".join(str(x) for x in sorted(map(int, s.split())))