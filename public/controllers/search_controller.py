from models.flight_model import search, get_all


class SearchController:
    def search_flights(self, from_city: str, to_city: str, date: str):
        if not all([from_city, to_city, date]):
            return [], 'Please fill in all required fields'
        results = search(from_city, to_city, date)
        if not results:
            return [], 'No flights found for this route and date'
        return results, None

    def get_from_cities(self) -> list[str]:
        flights = get_all()
        return sorted({f['from_city'] for f in flights if int(f.get('available_seats', 0)) > 0})

    def get_to_cities(self, from_city: str = '') -> list[str]:
        flights = get_all()
        if from_city:
            flights = [f for f in flights
                       if f['from_city'].strip().lower() == from_city.strip().lower()]
        return sorted({f['to_city'] for f in flights if int(f.get('available_seats', 0)) > 0})

    def get_dates(self, from_city: str = '', to_city: str = '') -> list[str]:
        flights = get_all()
        if from_city:
            flights = [f for f in flights
                       if f['from_city'].strip().lower() == from_city.strip().lower()]
        if to_city:
            flights = [f for f in flights
                       if f['to_city'].strip().lower() == to_city.strip().lower()]
        return sorted({f['date'] for f in flights if int(f.get('available_seats', 0)) > 0})
