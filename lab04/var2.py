products = ["Клавиатура", "Мышь", "Монитор", "Кабель"]
amounts = [12, 4, 7, 25]

stock = {product: amount for product, amount in zip(products, amounts)}
list_pr = [product for product, amount in zip(products, amounts) if amount < 10]

print("Остатки на складе: ")
for i, (product, amount) in enumerate(stock.items(), start=1):
    print(f"{i}. {product}: {amount} шт.")

print("-------------------------")
print("Остатки: ", stock)
print("Товары к заказу: ", list_pr)
