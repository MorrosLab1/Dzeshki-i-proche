# 1
def print_quote():
    print('"Don\'t let the noise of others\' opinions')
    print('drown out your own inner voice."')
    print("                                Steve Jobs")


# 2
def odd_numbers(a, b):
    if a > b:
        a, b = b, a
    for n in range(a, b + 1):
        if n % 2 != 0:
            print(n)


# 3
def draw_line(length, direction, sym):
    if direction == "h":
        print(sym * length)
    elif direction == "v":
        for _ in range(length):
            print(sym)


# 4
def max_four(a, b, c, d):
    m = a
    for x in (b, c, d):
        if x > m:
            m = x
    return m


# 5
def range_sum(a, b):
    if a > b:
        a, b = b, a
    total = 0
    for n in range(a, b + 1):
        total += n
    return total


# 6
def is_prime(n):
    if n < 2:
        return False
    for d in range(2, n):
        if n % d == 0:
            return False
    return True


# 7
def is_lucky(n):
    s = str(abs(n))
    if len(s) != 6:
        return False
    left = int(s[0]) + int(s[1]) + int(s[2])
    right = int(s[3]) + int(s[4]) + int(s[5])
    return left == right