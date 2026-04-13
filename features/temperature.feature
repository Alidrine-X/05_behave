@temperature
Feature: Omvandla temperaturer

# Givet temperaturen 32°F, ska funktionen svara 0°C
Scenario: Omvandla från Fahrenheit till Celsius
    Given att temperaturen är 32 i Fahrenheit
    When temperaturen omvandlas till Celsius
    Then ska resultatet vara 0 grader


# Givet temperaturen 100°C, ska funktionen svara 212°F
Scenario: Omvandla från Celsius till Fahrenheit
    Given att temperaturen är 100 i Celsius
    When temperaturen omvandlas till Fahrenheit
    Then ska resultatet vara 212 grader


# Testar en lista med omvandlingar där taggarna <fahrenheit> och
# <celsius> matchas mot kolumnerna i tabellen
Scenario Outline: Många omvandlingar
    Given att temperaturen är <fahrenheit> i Fahrenheit
    When temperaturen omvandlas till Celsius
    Then ska resultatet vara <celsius> grader

    Examples:

      | fahrenheit | celsius |
      | 32         | 0       |
      | 212        | 100     |
      | -40        | -40     |
