from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem


def main():
    movie = Movie("Back to the Future", 20)
    customer = Customer("John", 26)
    result = BookingSystem().book_ticket(customer, movie, 2)
    print(f"Booking result:  {result['message']}")
    print(f"Seats remaining for {movie.title}: {movie.available_seats}")


if __name__ == "__main__":
    main()
