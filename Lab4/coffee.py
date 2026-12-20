from abc import ABC, abstractmethod


# Порождающий паттерн — Factory Method

class Coffee:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class CoffeeFactory(ABC):
    @abstractmethod
    def create_coffee(self):
        pass


class EspressoFactory(CoffeeFactory):
    def create_coffee(self):
        return Coffee("Эспрессо", 120)


class AmericanoFactory(CoffeeFactory):
    def create_coffee(self):
        return Coffee("Американо", 150)


class CappuccinoFactory(CoffeeFactory):
    def create_coffee(self):
        return Coffee("Капучино", 200)


class LatteFactory(CoffeeFactory):
    def create_coffee(self):
        return Coffee("Латте", 220)


class RafFactory(CoffeeFactory):
    def create_coffee(self):
        return Coffee("Раф", 250)


# Структурный паттерн — Decorator

class CoffeeDecorator:
    def __init__(self, coffee, name, price):
        self.coffee = coffee
        self.addition_name = name
        self.addition_price = price

    @property
    def name(self):
        return self.coffee.name + " + " + self.addition_name

    @property
    def price(self):
        return self.coffee.price + self.addition_price


class Syrup(CoffeeDecorator):
    def __init__(self, coffee):
        super().__init__(coffee, "Сироп", 30)


class PlantMilk(CoffeeDecorator):
    def __init__(self, coffee):
        super().__init__(coffee, "Растительное молоко", 50)


class ExtraShot(CoffeeDecorator):
    def __init__(self, coffee):
        super().__init__(coffee, "Дополнительный шот", 60)


# Поведенческий паттерн — Strategy

class DiscountStrategy(ABC):
    @abstractmethod
    def calculate(self, price):
        pass


class NoDiscount(DiscountStrategy):
    def calculate(self, price):
        return price


class StudentDiscount(DiscountStrategy):
    def calculate(self, price):
        return round(price * 0.90, 2)


class RegularDiscount(DiscountStrategy):
    def calculate(self, price):
        return round(price * 0.85, 2)


# Сервис оплаты

class PaymentService:
    def pay(self, amount):
        return True


# Заказ

class Order:
    def __init__(self, coffee, discount):
        self.coffee = coffee
        self.discount = discount

    def total(self):
        return self.discount.calculate(self.coffee.price)

    def checkout(self, payment_service):
        return payment_service.pay(self.total())
