import tkinter as tk
from views import theme


class AddFlightView(tk.Frame):
    def __init__(self, parent, on_save, on_back):
        super().__init__(parent, bg=theme.BG)
        self._on_save = on_save
        self._err_var = tk.StringVar()
        self._build(on_back)

    def _build(self, on_back):
        self.pack(fill='both', expand=True)

        hdr = tk.Frame(self, bg=theme.PRIMARY, padx=24, pady=14)
        hdr.pack(fill='x')
        tk.Button(hdr, text='← Back', font=theme.SMALL_FONT,
                  bg='white', fg=theme.PRIMARY, bd=0, padx=10, pady=4,
                  cursor='hand2', command=on_back).pack(side='left')
        tk.Label(hdr, text='Add New Flight', font=theme.HEADING_FONT,
                 fg='white', bg=theme.PRIMARY).pack(side='left', padx=16)

        outer = tk.Frame(self, bg=theme.BG)
        outer.place(relx=0.5, rely=0.5, anchor='center')

        tk.Label(outer, text='Flight Details', font=theme.HEADING_FONT,
                 fg=theme.PRIMARY, bg=theme.BG).pack(pady=(0, 18))

        card = tk.Frame(outer, bg=theme.BG_SECONDARY, padx=48, pady=32,
                        highlightbackground=theme.BORDER, highlightthickness=1)
        card.pack()

        self._vars = {k: tk.StringVar() for k in [
            'airline', 'flight_number', 'from_city', 'to_city',
            'date', 'departure_time', 'arrival_time', 'duration',
            'price', 'total_seats',
        ]}

        left_col = tk.Frame(card, bg=theme.BG_SECONDARY)
        left_col.pack(side='left', padx=(0, 32))
        right_col = tk.Frame(card, bg=theme.BG_SECONDARY)
        right_col.pack(side='left')

        left_fields = [
            ('Airline Name',          'airline'),
            ('Flight Number',         'flight_number'),
            ('From City',             'from_city'),
            ('To City',               'to_city'),
            ('Date  (YYYY-MM-DD)',    'date'),
        ]
        right_fields = [
            ('Departure Time  (HH:MM)', 'departure_time'),
            ('Arrival Time  (HH:MM)',   'arrival_time'),
            ('Duration  (e.g. 2h 30m)', 'duration'),
            ('Price  (₹)',              'price'),
            ('Total Seats',             'total_seats'),
        ]

        for col_frame, fields in [(left_col, left_fields), (right_col, right_fields)]:
            for label, key in fields:
                tk.Label(col_frame, text=label, font=theme.LABEL_FONT,
                         fg=theme.TEXT, bg=theme.BG_SECONDARY, anchor='w').pack(
                    fill='x', pady=(10, 2))
                tk.Entry(col_frame, textvariable=self._vars[key],
                         font=theme.BODY_FONT, bd=0, relief='flat',
                         highlightthickness=1, highlightbackground=theme.BORDER,
                         highlightcolor=theme.PRIMARY,
                         bg='white', fg=theme.TEXT, width=24).pack(fill='x', ipady=7)

        tk.Label(card, textvariable=self._err_var, font=theme.SMALL_FONT,
                 fg=theme.ERROR, bg=theme.BG_SECONDARY, anchor='w').pack(fill='x', pady=(12, 0))

        tk.Button(card, text='Save Flight', font=theme.BTN_FONT,
                  bg=theme.PRIMARY, fg='white',
                  activebackground=theme.PRIMARY_LIGHT, activeforeground='white',
                  bd=0, padx=28, pady=10, cursor='hand2',
                  command=self._submit).pack(pady=(16, 0))

    def _submit(self):
        self._err_var.set('')
        data = {k: v.get().strip() for k, v in self._vars.items()}
        self._on_save(data)

    def show_error(self, msg: str):
        self._err_var.set(msg)
