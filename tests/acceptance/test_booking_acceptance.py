from drivers.booking_driver import BookingDriver

# Successful scenarios

def test_successful_booking():
    driver=BookingDriver()
    # Given a movie has 20 seats
    driver.create_movie('The Batman',20)
    # And a customer is 25 years old
    driver.create_customer('John',25)
    # When 2 tickets are booked
    driver.book_tickets(2)
    # Then booking succeeds
    assert driver.booking_was_successful()
    # And 18 seats remain
    assert driver.seats_remaining()==18

def test_customer_is_exactly_13():
    driver=BookingDriver()
    # Given a movie has 10 seats
    driver.create_movie('The Batman',10)
    # And a customer is 13 years old
    driver.create_customer('Sam',13)
    # When 1 ticket is booked
    driver.book_tickets(1)
    # Then booking succeeds
    assert driver.booking_was_successful()
    # And 9 seats remain
    assert driver.seats_remaining()==9

def test_booking_all_remaining_seats():
    driver=BookingDriver()
    # Given a movie has 5 seats
    driver.create_movie('The Batman',5)
    # And a customer is 30 years old
    driver.create_customer('Alex',30)
    # When 5 tickets are booked
    driver.book_tickets(5)
    # Then booking succeeds
    assert driver.booking_was_successful()
    # And 0 seats remain
    assert driver.seats_remaining()==0

# Failure scenarios

def test_underage_customer():
    driver=BookingDriver()
    # Given a movie has 20 seats
    driver.create_movie('The Batman',20)
    # And a customer is 12 years old
    driver.create_customer('Tim',12)
    # When 1 ticket is booked
    driver.book_tickets(1)
    # Then booking fails
    assert not driver.booking_was_successful()
    assert driver.booking_message()=='Customer does not meet age requirement'

def test_invalid_ticket_quantity():
    driver=BookingDriver()
    # Given a movie has 20 seats
    driver.create_movie('The Batman',20)
    # And a customer is 25 years old
    driver.create_customer('John',25)
    # When 0 tickets are booked
    driver.book_tickets(0)
    # Then booking fails
    assert not driver.booking_was_successful()
    assert driver.booking_message()=='Invalid ticket quantity'

def test_insufficient_seats():
    driver=BookingDriver()
    # Given a movie has 3 seats
    driver.create_movie('The Batman',3)
    # And a customer is 25 years old
    driver.create_customer('John',25)
    # When 5 tickets are booked
    driver.book_tickets(5)
    # Then booking fails
    assert not driver.booking_was_successful()
    assert driver.booking_message()=='Not enough seats available'

def test_sold_out_movie():
    driver=BookingDriver()
    # Given a movie has 0 seats
    driver.create_movie('The Batman',0)
    # And a customer is 25 years old
    driver.create_customer('John',25)
    # When 1 ticket is booked
    driver.book_tickets(1)
    # Then booking fails
    assert not driver.booking_was_successful()
    assert driver.booking_message()=='Movie sold out'
