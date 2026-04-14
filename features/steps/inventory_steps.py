from behave.api.pending_step import StepNotImplementedError
from behave import given, when, then
from src.inventory.inv_manager import Stock, StockItem


@given(u'att det är en ny produkt')
def step_new_stock(context):
    context.stock = Stock()


@when(u'produkten {name} med antal {amount:d} läggs till')
def step_add_product(context, name, amount):
    new_stock = StockItem(name, amount)
    context.stock.add_product(new_stock)


@then(u'ska lagret innehålla {expected_amount:d} stycken av produkten {expected_name}')
def step_check_name_and_amount(context, expected_amount, expected_name):
    found_item = None
    for item in context.stock.items:
        if item.name == expected_name:
            found_item = item
            print("Then ska amount vara: ", found_item.amount, expected_amount)
            break

    assert found_item is not None
    assert found_item.amount == expected_amount


@given(u'att det finns {amount:d} stycken av produkten {name}')
def step_existing_product(context, amount, name):
    context.stock = Stock()
    new_stock = StockItem(name, amount)
    context.stock.add_product(new_stock)


@when(u'antalet minskas med {amount:d} stycken av produkten {name}')
def step_decrease_stock(context, amount, name):
    context.stock.decrease_stock(name, amount)


@when(u'antalet ökas med {amount:d} stycken av produkten {name}')
def step_increase_stock(context, amount, name):
    context.stock.increase_stock(name, amount)