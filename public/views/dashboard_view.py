import tkinter as tk
from tkinter import ttk
from views import theme


class DashboardView(tk.Frame):
    def __init__(self, parent, user, bookings, on_search, on_logout):
        super().__init__(parent, bg=theme.BG)
        self._build(user, bookings, on_search, on_logout)

    def _build(self, user, bookings, on_search, on_logout):
        self.pack(fill='both', expand=True)

        # ── Header ──────────────────────────────────────────────────────────
        hdr = tk.Frame(self, bg=theme.PRIMARY, padx=24, pady=14)
        hdr.pack(fill='x')
        tk.Label(hdr, text='✈  Airline Booking', font=theme.HEADING_FONT,
                 fg='white', bg=theme.PRIMARY).pack(side='left')
        tk.Label(hdr, text=f'Welcome, {user["name"]}', font=theme.BODY_FONT,
                 fg='#B3D4F5', bg=theme.PRIMARY).pack(side='left', padx=20)
        tk.Button(hdr, text='Logout', font=theme.SMALL_FONT,
                  bg='white', fg=theme.PRIMARY,
                  activebackground=theme.ACCENT, activeforeground=theme.PRIMARY,
                  bd=0, padx=14, pady=5, cursor='hand2',
                  command=on_logout).pack(side='right')

        # ── Body ─────────────────────────────────────────────────────────────
        body = tk.Frame(self, bg=theme.BG, padx=36, pady=24)
        body.pack(fill='both', expand=True)

        top = tk.Frame(body, bg=theme.BG)
        top.pack(fill='x', pady=(0, 18))
        tk.Label(top, text='My Bookings', font=theme.HEADING_FONT,
                 fg=theme.TEXT, bg=theme.BG).pack(side='left')
        tk.Button(top, text='+ Search Flights', font=theme.BTN_FONT,
                  bg=theme.PRIMARY, fg='white',
                  activebackground=theme.PRIMARY_LIGHT, activeforeground='white',
                  bd=0, padx=18, pady=8, cursor='hand2',
                  command=on_search).pack(side='right')

        # ── Table ────────────────────────────────────────────────────────────
        cols = ('Booking ID', 'Airline', 'Flight', 'From', 'To', 'Date', 'Seat', 'Status')
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('D.Treeview', background=theme.BG, fieldbackground=theme.BG,
                        foreground=theme.TEXT, font=theme.BODY_FONT, rowheight=30)
        style.configure('D.Treeview.Heading', background=theme.PRIMARY,
                        foreground='white', font=theme.LABEL_FONT)
        style.map('D.Treeview', background=[('selected', theme.ACCENT)])

        frm = tk.Frame(body, bg=theme.BG)
        frm.pack(fill='both', expand=True)

        tree = ttk.Treeview(frm, columns=cols, show='headings',
                            style='D.Treeview', selectmode='none')
        vsb = ttk.Scrollbar(frm, orient='vertical', command=tree.yview)
        tree.configure(yscrollcommand=vsb.set)
        vsb.pack(side='right', fill='y')
        tree.pack(fill='both', expand=True)

        widths = [100, 100, 80, 90, 90, 90, 60, 80]
        for col, w in zip(cols, widths):
            tree.heading(col, text=col)
            tree.column(col, width=w, anchor='center')

        if bookings:
            for b in bookings:
                tree.insert('', 'end', values=(
                    b['booking_id'], b['airline'], b['flight_number'],
                    b['from_city'], b['to_city'], b['date'],
                    b['seat_number'], b['status'].title(),
                ))
        else:
            tk.Label(body,
                     text='No bookings yet — click "Search Flights" to get started!',
                     font=theme.BODY_FONT, fg=theme.TEXT_MUTED, bg=theme.BG).pack(pady=16)
