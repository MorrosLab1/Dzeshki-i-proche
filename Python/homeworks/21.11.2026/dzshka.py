# 1
s = input().lower().replace(" ", "")
print(s == s[::-1])

# 2
text = input()
words = input().split()
for w in words:
  text = text.replace(w, w.upper())
print(text)

# 3
text = input()
count = 0
for ch in text:
  if ch in ".!?":
    count += 1
print(count)