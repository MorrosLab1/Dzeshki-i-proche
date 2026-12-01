# 1
def show_quote():
    print('"Don\'t compare yourself with anyone in this world...')
    print('if you do so, you are insulting yourself."')
    print("                                        Bill Gates")


# 2
def even_between(a, b):
    if a > b:
        a, b = b, a
    for i in range(a, b + 1):
        if i % 2 == 0:
            print(i)


# 3
def draw_square(size, sym, filled):
    for i in range(size):
        if filled or i == 0 or i == size - 1:
            print(sym * size)
        else:
            print(sym + " " * (size - 2) + sym if size > 1 else sym)


# 4
def min_of_five(a, b, c, d, e):
    return min(a, b, c, d, e)


# 5
def prod_in_range(a, b):
    if a > b:
        a, b = b, a
    p = 1
    for i in range(a, b + 1):
        p *= i
    return p


# 6
def count_digits(n):
    return len(str(abs(n)))


# 7
def is_palindrome(n):
    s = str(abs(n))
    return s == s[::-1]