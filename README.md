\# Movie Ticket Booking System



CSCN73010 Software Quality III - Assignment 4



A simple movie ticket booking system packaged as a Python package and tested with automated acceptance tests written in Given/When/Then format.



\## Business Rules



1\. Customers must be at least 13 years old to book tickets.

2\. Ticket quantity must be greater than zero.

3\. Customers cannot book more tickets than available seats.

4\. Successful bookings reduce the available seat count.

5\. Sold-out movies cannot accept additional bookings.



\## Project Structure



\- src/movie\_booking - application code

\- drivers - Application Driver Layer

\- tests/unit - unit tests

\- tests/acceptance - acceptance scenarios and tests

\- pyproject.toml - packaging configuration



\## How to Use



1\. Create and activate a virtual environment.

2\. Install the tools: python -m pip install pytest build twine

3\. Run the tests: python -m pytest -v

4\. Build the package: python -m build

5\. Install the wheel from the dist folder: pip install dist/movie\_booking\_system-1.0.0-py3-none-any.whl

6\. Run the app: movie-booking

