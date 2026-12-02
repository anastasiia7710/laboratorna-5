text = "learn Python learn"
search = "learn"
replace_with = "study"
cleaned = text.strip()
print("1. Після strip():", cleaned)
print("2. Великими:", cleaned.upper())
print("   Малими:", cleaned.lower())
print("3. Кількість 'learn':", cleaned.count(search))
print("4. Індекс першого 'learn':", cleaned.find(search))
replaced = cleaned.replace(search, replace_with)
print("5. Після заміни:", replaced)
words = cleaned.split()
print("6. Слова:", words)
print("   Кількість слів:", len(words))
