import csv
import hashlib
import os
import uuid

_DB   = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'database')
_FILE = os.path.join(_DB, 'users.csv')
_FIELDS = ['id', 'name', 'email', 'password', 'phone']


def _ensure():
    os.makedirs(_DB, exist_ok=True)
    if not os.path.exists(_FILE):
        with open(_FILE, 'w', newline='') as f:
            csv.DictWriter(f, fieldnames=_FIELDS).writeheader()


def _hash(pw: str) -> str:
    return hashlib.sha256(pw.encode()).hexdigest()


def get_by_email(email: str):
    _ensure()
    with open(_FILE, newline='') as f:
        for row in csv.DictReader(f):
            if row['email'].strip().lower() == email.strip().lower():
                return row
    return None


def create(name: str, email: str, password: str, phone: str):
    if get_by_email(email):
        return None, 'Email already registered'
    _ensure()
    user = {
        'id':       uuid.uuid4().hex[:8],
        'name':     name,
        'email':    email,
        'password': _hash(password),
        'phone':    phone,
    }
    with open(_FILE, 'a', newline='') as f:
        csv.DictWriter(f, fieldnames=_FIELDS).writerow(user)
    return user, None


def authenticate(email: str, password: str):
    user = get_by_email(email)
    if not user:
        return None, 'Email not found'
    if user['password'] != _hash(password):
        return None, 'Incorrect password'
    return user, None
