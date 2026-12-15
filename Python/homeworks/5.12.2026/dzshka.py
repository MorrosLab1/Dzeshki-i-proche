# 1
def print_quote():
    print('"Don\'t compare yourself with anyone in this world...')
    print('if you do so, you are insulting yourself."')
    print("                                        Bill Gates")


# 2
def even_numbers(a, b):
    if a > b:
        a, b = b, a
    for n in range(a, b + 1):
        if n % 2 == 0:
            print(n)


# 3
def draw_square(size, sym, filled):
    for row in range(size):
        line = ""
        for col in range(size):
            if filled or row == 0 or row == size - 1 or col == 0 or col == size - 1:
                line += sym
            else:
                line += " "
        print(line)


# 4
def min_five(a, b, c, d, e):
    m = a
    for x in (b, c, d, e):
        if x < m:
            m = x
    return m


# 5
def range_product(a, b):
    if a > b:
        a, b = b, a
    res = 1
    for n in range(a, b + 1):
        res *= n
    return res


# 6
def digit_count(n):
    s = str(abs(n))
    return len(s)


# 7
def is_palindrome(n):
    s = str(abs(n))
    half = len(s) // 2
    first = s[:half]
    second = s[-half:][::-1] if half > 0 else ""
    return first == second