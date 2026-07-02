from models.booking_model import get_by_user, get_booked_seats, create
from models.flight_model import decrement_seat


class BookingController:
    def get_user_bookings(self, user_id: str):
        return get_by_user(user_id)

    def get_booked_seats(self, flight_id: str):
        return get_booked_seats(flight_id)

    def confirm_booking(self, user: dict, flight: dict, seat_number: str):
        booking = create(user, flight, seat_number)
        decrement_seat(flight['flight_id'])
        return booking
