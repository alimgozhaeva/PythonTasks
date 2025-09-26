arr = list(map(float, input("Введите числа через пробел: ").split()))
X = float(input("Введите X: "))
print("Есть!" if X in arr else "Нет!")
