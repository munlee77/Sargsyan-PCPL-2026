import pytest
from unittest.mock import Mock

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


# Тестирование Factory Method

@pytest.mark.parametrize("factory, name, price", [
    (EspressoFactory(), "Эспрессо", 120),
    (AmericanoFactory(), "Американо", 150),
    (CappuccinoFactory(), "Капучино", 200),
    (LatteFactory(), "Латте", 220),
    (RafFactory(), "Раф", 250)
])
def test_factory(factory, name, price):
    coffee = factory.create_coffee()

    assert coffee.name == name
    assert coffee.price == price


# Тестирование Decorator

def test_syrup():
    coffee = EspressoFactory().create_coffee()
    coffee = Syrup(coffee)

    assert coffee.price == 150
    assert coffee.name == "Эспрессо + Сироп"


def test_plant_milk():
    coffee = LatteFactory().create_coffee()
    coffee = PlantMilk(coffee)

    assert coffee.price == 270


def test_extra_shot():
    coffee = AmericanoFactory().create_coffee()
    coffee = ExtraShot(coffee)

    assert coffee.price == 210


def test_multiple_additions():
    coffee = LatteFactory().create_coffee()
    coffee = Syrup(coffee)
    coffee = PlantMilk(coffee)
    coffee = ExtraShot(coffee)

    assert coffee.price == 360


# Тестирование Strategy

@pytest.mark.parametrize("discount, expected", [
    (NoDiscount(), 200),
    (StudentDiscount(), 180),
    (RegularDiscount(), 170)
])
def test_discount(discount, expected):
    assert discount.calculate(200) == expected


# Тестирование заказа

def test_order():
    coffee = LatteFactory().create_coffee()
    coffee = Syrup(coffee)

    order = Order(coffee, StudentDiscount())

    assert order.total() == 225


# Тестирование с использованием Mock

def test_successful_payment():
    coffee = LatteFactory().create_coffee()
    order = Order(coffee, NoDiscount())

    payment = Mock(spec=PaymentService)
    payment.pay.return_value = True

    assert order.checkout(payment) is True

    payment.pay.assert_called_once_with(220)


def test_failed_payment():
    coffee = LatteFactory().create_coffee()
    order = Order(coffee, NoDiscount())

    payment = Mock(spec=PaymentService)
    payment.pay.return_value = False

    assert order.checkout(payment) is False

    payment.pay.assert_called_once_with(220)
