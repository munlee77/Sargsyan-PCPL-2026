Feature: Coffee order

  Scenario: Order without additions
    Given a latte
    Then the order total is 220

  Scenario: Order with several additions
    Given a latte
    When I add syrup
    And I add plant milk
    Then the order total is 300

  Scenario: Order with student discount
    Given a latte
    When I add syrup
    And I select a student discount
    Then the order total is 225
