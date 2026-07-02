import csv
import os
import uuid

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


def add_flight(data: dict):
    _ensure()
    flight = {
        'flight_id':       uuid.uuid4().hex[:8].upper(),
        'airline':         data['airline'],
        'flight_number':   data['flight_number'],
        'from_city':       data['from_city'],
        'to_city':         data['to_city'],
        'date':            data['date'],
        'departure_time':  data['departure_time'],
        'arrival_time':    data['arrival_time'],
        'duration':        data['duration'],
        'price':           data['price'],
        'total_seats':     data['total_seats'],
        'available_seats': data['total_seats'],   # initially all seats available
    }
    with open(_FILE, 'a', newline='') as f:
        csv.DictWriter(f, fieldnames=_FIELDS).writerow(flight)
    return flight


def remove_flight(flight_id: str):
    rows = [r for r in get_all() if r['flight_id'] != flight_id]
    with open(_FILE, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=_FIELDS)
        w.writeheader()
        w.writerows(rows)
