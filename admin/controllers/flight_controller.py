from models.flight_model import get_all, add_flight, remove_flight


class FlightController:
    def get_flights(self):
        return get_all()

    def add_flight(self, data: dict):
        required = [
            'airline', 'flight_number', 'from_city', 'to_city',
            'date', 'departure_time', 'arrival_time', 'duration',
            'price', 'total_seats',
        ]
        for field in required:
            if not data.get(field, '').strip():
                return None, f'"{field.replace("_", " ").title()}" is required'
        try:
            seats = int(data['total_seats'])
            price = float(data['price'])
            if seats <= 0 or price <= 0:
                raise ValueError
        except ValueError:
            return None, 'Seats must be a positive integer and price a positive number'
        return add_flight(data), None

    def remove_flight(self, flight_id: str):
        remove_flight(flight_id)
