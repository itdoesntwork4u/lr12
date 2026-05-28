import json
import os

if not os.path.exists('products.json'):
    print("файл products.json не найден!")
    print("создаю файл с тестовыми данными")
    
    data = {
        "products": [
            {"name": "Шоколад", "price": 50, "available": True, "weight": 100},
            {"name": "Кофе", "price": 100, "available": False, "weight": 250},
            {"name": "Чай", "price": 70, "available": True, "weight": 50}
        ]
    }
    
    with open('products.json', 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
else:
    with open('products.json', encoding='utf-8') as file:
        data = json.load(file)

products = data['products']

print("\nтекущие продукты:")
print("-" * 30)
for product in products:
    print(f"название: {product['name']}")
    print(f"цена: {product['price']}")
    print(f"вес: {product['weight']}")
    print("в наличии" if product['available'] else "нет в наличии!")
    print()

answer = input("хотите добавить новый продукт? (да/нет): ")

if answer.lower() == "да" or answer.lower() == "д":
    print("\nвведите данные нового продукта:")
    
    name = input("название: ")
    
    try:
        price = int(input("цена: "))
        weight = int(input("вес: "))
    except ValueError:
        print("ошибка: цена и вес должны быть числами!")
        exit()
    
    available = input("в наличии? (да/нет): ").lower() == "да"
    
    new_product = {
        "name": name,
        "price": price,
        "available": available,
        "weight": weight
    }
    
    products.append(new_product)
    
    data['products'] = products
    
    with open('products.json', 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
    
    print("\n✅ Продукт добавлен!")
else:
    print("\nДобавление отменено.")

print("\n" + "=" * 30)
print("ИТОГОВЫЙ СПИСОК ПРОДУКТОВ:")
print("=" * 30)

for product in products:
    print(f"название: {product['name']}")
    print(f"цена: {product['price']}")
    print(f"вес: {product['weight']}")
    print("в наличии" if product['available'] else "нет в наличии!")
    print()