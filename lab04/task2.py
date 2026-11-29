names = ["Анна", "Борис", "Вера", "Глебасик"]
grade = [5, 4, 3, 5]

formatted = [f"{name}: {score}" for
             name, score in zip(names, grade)]

for line in formatted:
    print(line)
