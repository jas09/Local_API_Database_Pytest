Feature: Verify if Book is added and deleted using Library API

  @smoke @library @regression
  Scenario: Verify user can add a book successfully

    Given the user is authenticated as "jas2"
    And a valid book payload is available
    And a unique book number is generated

    When the user adds a new book

    Then the response status code should be 200
    And a book ID should be returned
    And the add book response message should be "successfully added"


  @regression @library @smoke
  Scenario Outline: Verify book creation for different users

    Given the user is authenticated as "<username>"
    And a valid book payload is available
    And a unique book number is generated

    When the user adds a new book

    Then the response status code should be <statusCode>

    Examples:
      | username | statusCode |
      | jas      | 200        |
      | jas1     | 200        |
      | jas2     | 200        |
      | jas3     | 200        |
      | jas4     | 200        |
      | jas5     | 200        |
      | jas6     | 200        |
      | jas7     | 200        |