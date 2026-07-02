import csv
import os

_DB   = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'database')
_FILE = os.path.join(_DB, 'flights.csv')
_FIELDS = [
    'flight_id', 'airline', 'flight_number', 'from_city', 'to_city',
    'date', 'departure_time', 'arrival_time', 'duration', 'price',
    'total_seats', 'available_seats',
]


def _ensure():
    os.makedirs(_DB, exist_ok=True)
    if not os.path.exists(_FILE):
        with open(_FILE, 'w', newline='') as f:
            csv.DictWriter(f, fieldnames=_FIELDS).writeheader()


def get_all():
    _ensure()
    with open(_FILE, newline='') as f:
        return list(csv.DictReader(f))


def get_by_id(flight_id: str):
    for f in get_all():
        if f['flight_id'] == flight_id:
            return f
    return None


def search(from_city: str, to_city: str, date: str):
    return [
        f for f in get_all()
        if f['from_city'].strip().lower() == from_city.strip().lower()
        and f['to_city'].strip().lower() == to_city.strip().lower()
        and f['date'].strip() == date.strip()
        and int(f.get('available_seats', 0)) > 0
    ]


def decrement_seat(flight_id: str):
    rows = get_all()
    for row in rows:
        if row['flight_id'] == flight_id:
            row['available_seats'] = str(max(0, int(row['available_seats']) - 1))
    with open(_FILE, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=_FIELDS)
        w.writeheader()
        w.writerows(rows)
