# 1
x = int(input())
y = int(input())
print(x**y)

# 2
c2 = 0
for i in range(100, 1000):
  s = str(i)
  if len(set(s)) < 3:
    c2 += 1
print(c2)

# 3
c3 = 0
for i in range(100, 10000):
  s = str(i)
  if len(set(s)) == len(s):
    c3 += 1
print(c3)

# 4
n = input().strip()
sign = "-" if n.startswith("-") else ""
res = "".join(ch for ch in n if ch not in "36-")
print(sign + res if res else sign + "0")