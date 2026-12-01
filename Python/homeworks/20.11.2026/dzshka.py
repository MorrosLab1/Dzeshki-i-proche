# 1
try:
  n = int(input())
  print(n**2)
except ValueError:
  print("Введите целое число")

# 2
try:
  a = int(input())
  b = int(input())
  print(a / b)
except ValueError:
  print("Нужно ввести два целых числа")
except ZeroDivisionError:
  print("На ноль делить нельзя")

# 3
days = [
    "Понедельник",
    "Вторник",
    "Среда",
    "Четверг",
    "Пятница",
    "Суббота",
    "Воскресенье",
]
try:
  d = int(input())
  if d < 1 or d > 7:
    raise IndexError
  print(days[d - 1])
except ValueError:
  print("Введите номер дня")
except IndexError:
  print("Нет такого дня")
finally:
  print("Проверка завершена")