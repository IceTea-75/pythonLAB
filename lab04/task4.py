words = ['Александр', 'Баир', 'Баин', 'Баян', 'Бэлик', 'Александр']

words_len = {}
for w in words:
    words_len[w] = len(w)

words_len_2 = {w: len(w) for w in words}

print("Словарь (цикл):")
for key, value in words_len.items():
    print(f"{key}:{value}")

print("-------------------------")

print("Словарь (dict comprehension):")
for key, value in words_len_2.items():
    print(f"{key}:{value}")
