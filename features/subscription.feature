
Feature: Hantera prenumerationer

    Scenario: En ny användare ska registreras på gratisnivån
        Given en ny användare
        Then ska nivån vara Free

    Scenario: Uppgradera en användare till Premium
        Given en ny användare
        When användaren uppgraderar prenumerationen
        Then ska nivån vara Premium
