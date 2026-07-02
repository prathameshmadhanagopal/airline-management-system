from models.user_model import create, authenticate


class AuthController:
    def __init__(self):
        self.current_user = None

    def login(self, email: str, password: str):
        if not email or not password:
            return None, 'Please fill in all fields'
        user, err = authenticate(email, password)
        if user:
            self.current_user = user
        return user, err

    def signup(self, name: str, email: str, password: str, confirm: str, phone: str):
        if not all([name, email, password, confirm, phone]):
            return None, 'All fields are required'
        if password != confirm:
            return None, 'Passwords do not match'
        if len(password) < 6:
            return None, 'Password must be at least 6 characters'
        return create(name, email, password, phone)

    def logout(self):
        self.current_user = None
