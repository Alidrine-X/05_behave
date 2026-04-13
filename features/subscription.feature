@subscription
Feature: Hantera prenumerationer

    Scenario: En ny användare ska registreras på gratisnivån
        Given en ny användare
        Then ska nivån vara Free

    Scenario: Uppgradera en användare till Premium
        Given en ny användare
        When användaren uppgraderar prenumerationen
        Then ska nivån vara Premium

    Scenario: Uppgradera en användare till Ultra Deluxe
        Given en ny användare
        When användaren uppgraderar prenumerationen
        When användaren uppgraderar prenumerationen
        Then ska nivån vara Ultra Deluxe

    Scenario: En gratisanvändare ska betala 0 kr per månad
        Given en ny användare
        Then ska priset vara 0 kr

    Scenario: En premiumanvändare ska betala 100 kr per månad
        Given en ny användare
        When användaren uppgraderar prenumerationen
        Then ska priset vara 100 kr

