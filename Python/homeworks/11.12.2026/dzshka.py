# 1
def read_lines():
    lines = []
    for i in range(6):
        lines.append(input())
    while True:
        s = input()
        if s == "":
            break
        lines.append(s)
    return lines


# 2
def count_no_spaces(lines):
    total = 0
    for s in lines:
        total += len(s.replace(" ", ""))
    return total


# 3
def shortest_line(lines):
    shortest = lines[0]
    for s in lines:
        if len(s) < len(shortest):
            shortest = s
    return shortest


# 4
def reverse_with_lengths(lines):
    result = []
    for s in reversed(lines):
        result.append((s, len(s)))
    return result