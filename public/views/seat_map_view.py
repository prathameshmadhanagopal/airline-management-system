import math
import tkinter as tk
from tkinter import ttk
from views import theme


class SeatMapView(tk.Frame):
    def __init__(self, parent, flight, booked_seats, on_confirm, on_back):
        super().__init__(parent, bg=theme.BG)
        self._flight   = flight
        self._booked   = set(booked_seats)
        self._selected = None
        self._buttons  = {}
        self._on_confirm = on_confirm
        self._build(on_back)

    def _build(self, on_back):
        self.pack(fill='both', expand=True)

        # ── Header ─────────────────────────────────────────────────────────
        hdr = tk.Frame(self, bg=theme.PRIMARY, padx=24, pady=14)
        hdr.pack(fill='x')
        tk.Button(hdr, text='← Back', font=theme.SMALL_FONT,
                  bg='white', fg=theme.PRIMARY, bd=0, padx=10, pady=4,
                  cursor='hand2', command=on_back).pack(side='left')
        tk.Label(hdr, text='Select Your Seat', font=theme.HEADING_FONT,
                 fg='white', bg=theme.PRIMARY).pack(side='left', padx=16)
        f = self._flight
        tk.Label(hdr,
                 text=f'{f["flight_number"]}  |  {f["from_city"]} → {f["to_city"]}  |  {f["date"]}',
                 font=theme.SMALL_FONT, fg='#B3D4F5', bg=theme.PRIMARY).pack(side='right')

        # ── Legend ─────────────────────────────────────────────────────────
        body = tk.Frame(self, bg=theme.BG, padx=24, pady=12)
        body.pack(fill='both', expand=True)

        legend = tk.Frame(body, bg=theme.BG)
        legend.pack(pady=(0, 10))
        for color, label in [
            (theme.SEAT_AVAILABLE, 'Available'),
            (theme.SEAT_OCCUPIED,  'Occupied'),
            (theme.SEAT_SELECTED,  'Selected'),
        ]:
            dot = tk.Frame(legend, bg=color, width=14, height=14,
                           highlightbackground=theme.BORDER, highlightthickness=1)
            dot.pack(side='left', padx=(14, 4))
            dot.pack_propagate(False)
            tk.Label(legend, text=label, font=theme.SMALL_FONT,
                     fg=theme.TEXT, bg=theme.BG).pack(side='left', padx=(0, 14))

        # ── Scrollable seat grid ────────────────────────────────────────────
        wrap = tk.Frame(body, bg=theme.BG)
        wrap.pack(fill='both', expand=True)

        canvas = tk.Canvas(wrap, bg=theme.BG, highlightthickness=0)
        vsb = ttk.Scrollbar(wrap, orient='vertical', command=canvas.yview)
        canvas.configure(yscrollcommand=vsb.set)
        vsb.pack(side='right', fill='y')
        canvas.pack(side='left', fill='both', expand=True)

        inner = tk.Frame(canvas, bg=theme.BG)
        win_id = canvas.create_window((0, 0), window=inner, anchor='nw')

        inner.bind('<Configure>',
                   lambda e: canvas.configure(scrollregion=canvas.bbox('all')))
        canvas.bind('<Configure>',
                    lambda e: canvas.itemconfig(win_id, width=e.width))
        canvas.bind('<Enter>',
                    lambda e: canvas.bind_all('<MouseWheel>', self._scroll(canvas)))
        canvas.bind('<Leave>', lambda e: canvas.unbind_all('<MouseWheel>'))

        # Column headers
        hrow = tk.Frame(inner, bg=theme.BG)
        hrow.pack(padx=20, pady=(10, 4))
        tk.Label(hrow, text='Row', font=theme.SMALL_FONT,
                 fg=theme.TEXT_MUTED, bg=theme.BG, width=5).pack(side='left')
        for i, ltr in enumerate('ABCDEF'):
            if i == 3:
                tk.Label(hrow, text='', bg=theme.BG, width=4).pack(side='left')
            tk.Label(hrow, text=ltr, font=theme.SMALL_FONT,
                     fg=theme.PRIMARY, bg=theme.BG, width=5).pack(side='left', padx=2)

        # Seat buttons
        total = int(self._flight.get('total_seats', 60))
        n_rows = math.ceil(total / 6)
        for r in range(1, n_rows + 1):
            rfrm = tk.Frame(inner, bg=theme.BG)
            rfrm.pack(padx=20, pady=2)
            tk.Label(rfrm, text=str(r), font=theme.SMALL_FONT,
                     fg=theme.TEXT_MUTED, bg=theme.BG, width=5).pack(side='left')
            for i, ltr in enumerate('ABCDEF'):
                if i == 3:
                    tk.Label(rfrm, text='', bg=theme.BG, width=4).pack(side='left')
                sid     = f'{r}{ltr}'
                booked  = sid in self._booked
                btn = tk.Button(
                    rfrm, text=sid, font=theme.SMALL_FONT, width=5, height=1,
                    bd=0, relief='flat', highlightthickness=1,
                    highlightbackground=theme.BORDER,
                    bg=theme.SEAT_OCCUPIED if booked else theme.SEAT_AVAILABLE,
                    fg='#90A4AE' if booked else theme.TEXT,
                    state='disabled' if booked else 'normal',
                    cursor='arrow' if booked else 'hand2',
                )
                btn.config(command=lambda s=sid, b=btn: self._select(s, b))
                btn.pack(side='left', padx=2)
                self._buttons[sid] = btn

        # ── Confirm bar ─────────────────────────────────────────────────────
        bar = tk.Frame(body, bg=theme.BG_SECONDARY, padx=24, pady=12,
                       highlightbackground=theme.BORDER, highlightthickness=1)
        bar.pack(fill='x', pady=(14, 0))

        self._sel_lbl = tk.Label(bar, text='No seat selected',
                                 font=theme.BODY_FONT, fg=theme.TEXT_MUTED,
                                 bg=theme.BG_SECONDARY)
        self._sel_lbl.pack(side='left')

        self._confirm_btn = tk.Button(
            bar, text='Confirm Seat', font=theme.BTN_FONT,
            bg=theme.PRIMARY, fg='white',
            activebackground=theme.PRIMARY_LIGHT, activeforeground='white',
            bd=0, padx=22, pady=8, state='disabled', cursor='arrow',
            command=self._confirm,
        )
        self._confirm_btn.pack(side='right')

    @staticmethod
    def _scroll(canvas):
        return lambda e: canvas.yview_scroll(int(-1 * (e.delta / 120)), 'units')

    def _select(self, seat_id: str, btn: tk.Button):
        if self._selected and self._selected in self._buttons:
            self._buttons[self._selected].config(
                bg=theme.SEAT_AVAILABLE, fg=theme.TEXT)
        self._selected = seat_id
        btn.config(bg=theme.SEAT_SELECTED, fg=theme.SEAT_SEL_FG)
        self._sel_lbl.config(text=f'Selected: Seat  {seat_id}', fg=theme.PRIMARY)
        self._confirm_btn.config(state='normal', cursor='hand2')

    def _confirm(self):
        if self._selected:
            self._on_confirm(self._selected)
