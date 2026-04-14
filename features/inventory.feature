@stock
# Skriv tester med BDD för ett lagerhanteringssystem. Testa att
# Det går att lägga till en valfri produkt: namn och antal är korrekt
# Det går att minska antalet av en specifik produkt

Feature: Lagerhantering

    Scenario: Lägg till ny produkt i lagret
      Given att det är en ny produkt
      When produkten Spade med antal 20 läggs till
      Then ska lagret innehålla 20 stycken av produkten Spade


    Scenario: Minska antal av en produkt
      Given att det finns 20 stycken av produkten Spade
      When antalet minskas med 7 stycken av produkten Spade
      Then ska lagret innehålla 13 stycken av produkten Spade


    Scenario: Öka antal av en produkt
      Given att det finns 20 stycken av produkten Spade
      When antalet ökas med 10 stycken av produkten Spade
      Then ska lagret innehålla 30 stycken av produkten Spade
