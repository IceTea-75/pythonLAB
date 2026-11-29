records = [
    {"name": "Алина", "score": 78, "attempts": 2},
    {"name": "Денис", "score": 55, "attempts": 1},
    {"name": "Мария", "score": 60, "attempts": 3},
    {"name": "Тимур", "score": 92, "attempts": 4},
    {"name": "София", "score": 81, "attempts": 3},
]

passed_loop = []
for item in records:
    if item["score"] >= 60 and item["attempts"] <= 3:
        passed_loop.append(item["name"])

passed_comp = [
    item["name"]
    for item in records
    if item["score"] >= 60 and item["attempts"] <= 3
]

print("Цикл:", passed_loop)
print("–––––––––––––––––––––––––––")
print("Comprehension:", passed_comp)
