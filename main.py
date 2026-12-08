cart = {}
def add_item(name, price):
    cart[name] = price
    print("Товар добавлен:", name)
def show_cart():
    print("Ваша корзина")
    if len(cart) == 0:
        print("Корзина пуста")
    else:
        for name, price in cart.items():
            print(name, "-", price, "руб.")
    print(" ")
add_item("Хлеб", 50)
add_item("Молоко", 90)
add_item("Яблоки", 120)
show_cart()
remove_item("Молоко")
show_cart()
telezka = []

A = input("Введие название продукта")


telezka.append[A]

def apply_sale(cart):
    if A == "молоко":
        print("у вас скидка 50%")

PROMOS = {"START10": 0.1, "VIP20": 0.2, "SALE50": 0.5}

def get_price(price, code):
    return round(price * (1 - PROMOS.get(code.strip().upper(), 0)), 2)