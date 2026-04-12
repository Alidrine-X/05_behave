from behave import given, when, then
from behave.api.pending_step import StepNotImplementedError
from src.subscription.sub_manager import SubscriptionManager

@given(u'en ny användare')
def step_new_user(context):
    context.sub = SubscriptionManager()

@then(u'ska nivån vara {level}')
def step_then_level_should_be_free(context, level):
    assert context.sub.get_level_name() == level

@when(u'användaren uppgraderar prenumerationen')
def step_user_upgrades(context):
    context.sub.upgrade()


