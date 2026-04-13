from behave import given, when, then
from behave.api.pending_step import StepNotImplementedError

from src.temperature.temp_manager import TemperatureManager


@given(u'att temperaturen är {value:d} i Fahrenheit')
def step_fahrenheit_value(context, value):
    context.manager = TemperatureManager("Fahrenheit", value)


@when(u'temperaturen omvandlas till Celsius')
def step_fahrenheit_to_celsius(context):
    context.result = context.manager.fahrenheit_to_celsius()


@then(u'ska resultatet vara {expected:d} grader')
def step_celsius_result(context, expected):
    assert context.result == expected


@given(u'att temperaturen är {value:d} i Celsius')
def step_celsius_value(context, value):
    context.manager = TemperatureManager("Celsius", value)


@when(u'temperaturen omvandlas till Fahrenheit')
def step_celsius_to_fahrenheit(context):
    context.result = context.manager.celsius_to_fahrenheit()

