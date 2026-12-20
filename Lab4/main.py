from coffee import (
    EspressoFactory,
    AmericanoFactory,
    CappuccinoFactory,
    LatteFactory,
    RafFactory,
    Syrup,
    PlantMilk,
    ExtraShot,
    NoDiscount,
    StudentDiscount,
    RegularDiscount,
    PaymentService,
    Order
)


def main():
    factories = {
        "1": EspressoFactory(),
        "2": AmericanoFactory(),
        "3": CappuccinoFactory(),
        "4": LatteFactory(),
        "5": RafFactory()
    }

    print("КОФЕЙНЯ")
    print("1. Эспрессо — 120 руб.")
    print("2. Американо — 150 руб.")
    print("3. Капучино — 200 руб.")
    print("4. Латте — 220 руб.")
    print("5. Раф — 250 руб.")

    choice = input("Выберите напиток: ")

    if choice not in factories:
        print("Некорректный выбор.")
        return

    coffee = factories[choice].create_coffee()

    print("\nДОПОЛНИТЕЛЬНЫЕ ИНГРЕДИЕНТЫ")

    if input("Добавить сироп (+30 руб.)? (да/нет): ").lower() == "да":
        coffee = Syrup(coffee)

    if input("Добавить растительное молоко (+50 руб.)? (да/нет): ").lower() == "да":
        coffee = PlantMilk(coffee)

    if input("Добавить дополнительный шот (+60 руб.)? (да/нет): ").lower() == "да":
        coffee = ExtraShot(coffee)

    discounts = {
        "1": NoDiscount(),
        "2": StudentDiscount(),
        "3": RegularDiscount()
    }

    print("\nСКИДКИ")
    print("1. Без скидки")
    print("2. Студенческая скидка — 10%")
    print("3. Скидка постоянного клиента — 15%")

    choice = input("Выберите скидку: ")

    if choice not in discounts:
        print("Некорректный выбор.")
        return

    order = Order(coffee, discounts[choice])

    print("\nЧЕК")
    print("Заказ:", coffee.name)
    print(f"Стоимость: {coffee.price:.2f} руб.")
    print(f"Скидка: {coffee.price - order.total():.2f} руб.")
    print(f"Итого: {order.total():.2f} руб.")

    if order.checkout(PaymentService()):
        print("Заказ успешно оформлен!")


if __name__ == "__main__":
    main()
