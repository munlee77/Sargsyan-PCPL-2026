from behave import given, when, then

from coffee import (
    LatteFactory,
    Syrup,
    PlantMilk,
    NoDiscount,
    StudentDiscount,
    Order
)


@given("a latte")
def step_given_latte(context):
    context.coffee = LatteFactory().create_coffee()
    context.discount = NoDiscount()


@when("I add syrup")
def step_add_syrup(context):
    context.coffee = Syrup(context.coffee)


@when("I add plant milk")
def step_add_milk(context):
    context.coffee = PlantMilk(context.coffee)


@when("I select a student discount")
def step_student_discount(context):
    context.discount = StudentDiscount()


@then("the order total is {amount:d}")
def step_check_total(context, amount):
    order = Order(context.coffee, context.discount)

    assert order.total() == amount
