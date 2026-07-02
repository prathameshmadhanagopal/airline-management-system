import os
import sys
import tkinter as tk
from tkinter import messagebox

# Make public/ the root for all intra-app imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from controllers.auth_controller import AuthController
from controllers.search_controller import SearchController
from controllers.booking_controller import BookingController
from views.login_view import LoginView
from views.signup_view import SignupView
from views.dashboard_view import DashboardView
from views.search_view import SearchView
from views.flight_list_view import FlightListView
from views.seat_map_view import SeatMapView
from views.payment_view import PaymentView


class App:
    W, H = 960, 680

    def __init__(self):
        self.root = tk.Tk()
        self.root.title('Airline Booking')
        self.root.geometry(f'{self.W}x{self.H}')
        self.root.resizable(False, False)
        self.root.configure(bg='#FFFFFF')
        self._centre_window()

        self._auth    = AuthController()
        self._search  = SearchController()
        self._booking = BookingController()

        self._view          = None   # current frame
        self._search_params = None
        self._active_flight = None

        self._show_login()

    # ── Window helpers ──────────────────────────────────────────────────────

    def _centre_window(self):
        self.root.update_idletasks()
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x  = (sw - self.W) // 2
        y  = (sh - self.H) // 2
        self.root.geometry(f'{self.W}x{self.H}+{x}+{y}')

    def _swap(self, view: tk.Frame):
        if self._view:
            self._view.destroy()
        self._view = view

    # ── View transitions ────────────────────────────────────────────────────

    def _show_login(self):
        self._swap(LoginView(self.root, self._on_login, self._show_signup))

    def _show_signup(self):
        self._swap(SignupView(self.root, self._on_signup, self._show_login))

    def _show_dashboard(self):
        bookings = self._booking.get_user_bookings(self._auth.current_user['id'])
        self._swap(DashboardView(
            self.root, self._auth.current_user, bookings,
            on_search=self._show_search,
            on_logout=self._on_logout,
        ))

    def _show_search(self):
        self._swap(SearchView(
            self.root,
            on_search=self._on_search,
            on_back=self._show_dashboard,
            get_from_cities=self._search.get_from_cities,
            get_to_cities=self._search.get_to_cities,
            get_dates=self._search.get_dates,
        ))

    def _show_flight_list(self, flights):
        self._swap(FlightListView(
            self.root, flights, self._search_params,
            on_select=self._on_flight_select,
            on_back=self._show_search,
        ))

    def _show_seat_map(self, flight):
        booked = self._booking.get_booked_seats(flight['flight_id'])
        self._swap(SeatMapView(
            self.root, flight, booked,
            on_confirm=self._on_seat_confirm,
            on_back=lambda: self._show_flight_list(
                self._search.search_flights(
                    self._search_params[0],
                    self._search_params[1],
                    self._search_params[2],
                )[0]
            ),
        ))

    def _show_payment(self, flight, seat):
        self._swap(PaymentView(
            self.root, flight, seat,
            on_pay=lambda details: self._on_payment(details, flight, seat),
            on_back=lambda: self._show_seat_map(flight),
        ))

    # ── Event handlers ──────────────────────────────────────────────────────

    def _on_login(self, email: str, password: str):
        user, err = self._auth.login(email, password)
        if err:
            self._view.show_error(err)
        else:
            self._show_dashboard()

    def _on_signup(self, name, email, password, confirm, phone):
        user, err = self._auth.signup(name, email, password, confirm, phone)
        if err:
            self._view.show_error(err)
        else:
            messagebox.showinfo('Account Created', 'Your account is ready. Please sign in.')
            self._show_login()

    def _on_logout(self):
        self._auth.logout()
        self._show_login()

    def _on_search(self, from_city, to_city, date, return_date):
        flights, err = self._search.search_flights(from_city, to_city, date)
        if err:
            self._view.show_error(err)
        else:
            self._search_params = (from_city, to_city, date, return_date)
            self._show_flight_list(flights)

    def _on_flight_select(self, flight):
        self._active_flight = flight
        self._show_seat_map(flight)

    def _on_seat_confirm(self, seat: str):
        self._show_payment(self._active_flight, seat)

    def _on_payment(self, details, flight, seat):
        booking = self._booking.confirm_booking(
            self._auth.current_user, flight, seat)
        messagebox.showinfo(
            'Booking Confirmed',
            f'Your flight is booked!\n\n'
            f'Booking ID : {booking["booking_id"]}\n'
            f'Flight     : {flight["airline"]} {flight["flight_number"]}\n'
            f'Route      : {flight["from_city"]} → {flight["to_city"]}\n'
            f'Date       : {flight["date"]}\n'
            f'Seat       : {seat}',
        )
        self._show_dashboard()

    def run(self):
        self.root.mainloop()


if __name__ == '__main__':
    App().run()
