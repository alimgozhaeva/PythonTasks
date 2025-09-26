s = input("Введите строку: ")
vowels = set("аеёиоуыэюяa")
count = sum(1 for c in s.lower() if c in vowels)
print("Количество гласных:", count)
