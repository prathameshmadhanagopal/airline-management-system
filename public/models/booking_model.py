import csv
import os
import uuid
from datetime import datetime

_DB   = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'database')
_FILE = os.path.join(_DB, 'bookings.csv')
_FIELDS = [
    'booking_id', 'user_id', 'user_name', 'flight_id', 'flight_number',
    'airline', 'from_city', 'to_city', 'date', 'departure_time',
    'seat_number', 'price', 'booking_date', 'status',
]


def _ensure():
    os.makedirs(_DB, exist_ok=True)
    if not os.path.exists(_FILE):
        with open(_FILE, 'w', newline='') as f:
            csv.DictWriter(f, fieldnames=_FIELDS).writeheader()


def get_by_user(user_id: str):
    _ensure()
    with open(_FILE, newline='') as f:
        return [r for r in csv.DictReader(f) if r['user_id'] == user_id]


def get_booked_seats(flight_id: str):
    _ensure()
    with open(_FILE, newline='') as f:
        return [
            r['seat_number'] for r in csv.DictReader(f)
            if r['flight_id'] == flight_id and r['status'] == 'confirmed'
        ]


def create(user: dict, flight: dict, seat_number: str):
    _ensure()
    booking = {
        'booking_id':    'BK' + uuid.uuid4().hex[:6].upper(),
        'user_id':       user['id'],
        'user_name':     user['name'],
        'flight_id':     flight['flight_id'],
        'flight_number': flight['flight_number'],
        'airline':       flight['airline'],
        'from_city':     flight['from_city'],
        'to_city':       flight['to_city'],
        'date':          flight['date'],
        'departure_time':flight['departure_time'],
        'seat_number':   seat_number,
        'price':         flight['price'],
        'booking_date':  datetime.now().strftime('%Y-%m-%d %H:%M'),
        'status':        'confirmed',
    }
    with open(_FILE, 'a', newline='') as f:
        csv.DictWriter(f, fieldnames=_FIELDS).writerow(booking)
    return booking
