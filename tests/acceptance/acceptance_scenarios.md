Feature: Movie Ticket Booking
Scenario: Successful booking
Given a movie has 20 seats
And a customer is 25 years old
When 2 tickets are booked
Then booking succeeds
And 18 seats remain

Scenario: Customer is exactly 13
Given a movie has 10 seats
And a customer is 13 years old
When 1 ticket is booked
Then booking succeeds
And 9 seats remain

Scenario: Booking all remaining seats
Given a movie has 5 seats
And a customer is 30 years old
When 5 tickets are booked
Then booking succeeds
And 0 seats remain

Scenario: Underage customer
Given a movie has 20 seats
And a customer is 12 years old
When 1 ticket is booked
Then booking fails

Scenario: Invalid ticket quantity
Given a movie has 20 seats
And a customer is 25 years old
When 0 tickets are booked
Then booking fails

Scenario: Insufficient seats
Given a movie has 3 seats
And a customer is 25 years old
When 5 tickets are booked
Then booking fails

Scenario: Sold out movie
Given a movie has 0 seats
And a customer is 25 years old
When 1 ticket is booked
Then booking fails
