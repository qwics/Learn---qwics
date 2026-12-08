cart = {}
PROMOS = {"START10": 0.1, "VIP20": 0.2, "SALE50": 0.5}

def add_item(name, price):
    cart[name] = price
    print("Товар добавлен:", name)

def remove_item(name):
    if name in cart:
        del cart[name]
        print("Товар удален:", name)
    else:
        print("Товар не найден:", name)

def show_cart():
    print("Ваша корзина")
    if len(cart) == 0:
        print("Корзина пуста")
    else:
        for name, price in cart.items():
            print(f"{name} - {price} руб.")
def get_price(price, code):
    discount = PROMOS.get(code.strip().upper(), 0)
    return round(price * (1 - discount), 2)

add_item("Хлеб", 50)
add_item("Молоко", 90)
add_item("Яблоки", 120)
show_cart()

remove_item("Молоко")
show_cart()

item_name = input("Введите название продукта: ")
item_price = float(input("Введите цену продукта: "))
promo_code = input("Введите промокод (если есть): ")

final_price = get_price(item_price, promo_code)
add_item(item_name, final_price)
show_cart()