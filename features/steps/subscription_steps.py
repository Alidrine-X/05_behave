from behave import given, when, then
from behave.api.pending_step import StepNotImplementedError
from src.subscription.sub_manager import SubscriptionManager

@given(u'en ny användare')
def step_new_user(context):
    context.sub = SubscriptionManager()

@then(u'ska nivån vara {level}')
def step_then_level_should_be_free(context, level):
    print("Then ska nivå vara: ", context.sub.get_level_name(), level)
    assert context.sub.get_level_name() == level

@when(u'användaren uppgraderar prenumerationen')
def step_user_upgrades(context):
    context.sub.upgrade()

@then(u'ska priset vara {price:d} kr')
def step_then_price(context, price):
    assert context.sub.get_level_price() == price



# {var} <- strängvariabel
# {var:d} <- digit (heltal)