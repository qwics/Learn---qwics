cart = {}


def add_item(name, price):
    cart[name] = price
    print("Товар добавлен:", name)


def remove_item(name):
    if name in cart:
        del cart[name]
        print("Товар удален:", name)
    else:
        print("Такого товара нет в корзине")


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





