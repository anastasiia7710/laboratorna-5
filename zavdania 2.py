first = "Information"
second = "Technology"
fragment = "Tech"
result = first + " " + second
print("1. Об'єднаний рядок:", result)
print("2. Дефіси:", "-" * 15)
print("3. Фрагмент є в рядку:", fragment in result)
print("4. Фрагмента немає в рядку:", fragment not in result)
print("5.", " ".join([result] * 3))
