import os
import sys
import tkinter as tk
from tkinter import messagebox

# Make admin/ the root for all intra-app imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from controllers.flight_controller import FlightController
from views.main_view import MainView
from views.add_flight_view import AddFlightView


class AdminApp:
    W, H = 1100, 700

    def __init__(self):
        self.root = tk.Tk()
        self.root.title('Airline Feeding')
        self.root.geometry(f'{self.W}x{self.H}')
        self.root.resizable(False, False)
        self.root.configure(bg='#FFFFFF')
        self._centre_window()

        self._ctrl = FlightController()
        self._view = None

        self._show_main()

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

    def _show_main(self):
        self._swap(MainView(
            self.root,
            flights=self._ctrl.get_flights(),
            on_add=self._show_add_flight,
            on_remove=self._on_remove,
        ))

    def _show_add_flight(self):
        self._swap(AddFlightView(
            self.root,
            on_save=self._on_save_flight,
            on_back=self._show_main,
        ))

    # ── Event handlers ──────────────────────────────────────────────────────

    def _on_save_flight(self, data: dict):
        flight, err = self._ctrl.add_flight(data)
        if err:
            self._view.show_error(err)
        else:
            messagebox.showinfo(
                'Flight Added',
                f'Flight  {flight["flight_number"]}  has been added successfully.',
            )
            self._show_main()

    def _on_remove(self, flight_id: str):
        self._ctrl.remove_flight(flight_id)
        self._show_main()

    def run(self):
        self.root.mainloop()


if __name__ == '__main__':
    AdminApp().run()
