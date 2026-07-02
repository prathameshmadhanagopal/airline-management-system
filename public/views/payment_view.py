import tkinter as tk
from views import theme


class PaymentView(tk.Frame):
    def __init__(self, parent, flight, seat, on_pay, on_back):
        super().__init__(parent, bg=theme.BG)
        self._on_pay  = on_pay
        self._err_var = tk.StringVar()
        self._build(flight, seat, on_back)

    def _build(self, flight, seat, on_back):
        self.pack(fill='both', expand=True)

        hdr = tk.Frame(self, bg=theme.PRIMARY, padx=24, pady=14)
        hdr.pack(fill='x')
        tk.Button(hdr, text='← Back', font=theme.SMALL_FONT,
                  bg='white', fg=theme.PRIMARY, bd=0, padx=10, pady=4,
                  cursor='hand2', command=on_back).pack(side='left')
        tk.Label(hdr, text='Payment', font=theme.HEADING_FONT,
                 fg='white', bg=theme.PRIMARY).pack(side='left', padx=16)

        outer = tk.Frame(self, bg=theme.BG)
        outer.place(relx=0.5, rely=0.5, anchor='center')

        # ── Booking summary ──────────────────────────────────────────────────
        summary = tk.Frame(outer, bg=theme.ACCENT, padx=32, pady=18,
                           highlightbackground=theme.BORDER, highlightthickness=1)
        summary.pack(fill='x', pady=(0, 18))
        tk.Label(summary, text='Booking Summary', font=theme.HEADING_FONT,
                 fg=theme.PRIMARY, bg=theme.ACCENT).pack(anchor='w', pady=(0, 8))

        for k, v in [
            ('Flight',    f'{flight["airline"]}  {flight["flight_number"]}'),
            ('Route',     f'{flight["from_city"]}  →  {flight["to_city"]}'),
            ('Date',      flight['date']),
            ('Departure', flight['departure_time']),
            ('Seat',      seat),
            ('Amount',    f'₹ {flight["price"]}'),
        ]:
            row = tk.Frame(summary, bg=theme.ACCENT)
            row.pack(fill='x', pady=1)
            tk.Label(row, text=f'{k}:', font=theme.SMALL_FONT,
                     fg=theme.TEXT_MUTED, bg=theme.ACCENT, width=12, anchor='w').pack(side='left')
            tk.Label(row, text=v, font=theme.BODY_FONT,
                     fg=theme.TEXT, bg=theme.ACCENT).pack(side='left')

        # ── Card details ─────────────────────────────────────────────────────
        card = tk.Frame(outer, bg=theme.BG_SECONDARY, padx=40, pady=24,
                        highlightbackground=theme.BORDER, highlightthickness=1)
        card.pack()
        tk.Label(card, text='Card Details', font=theme.HEADING_FONT,
                 fg=theme.PRIMARY, bg=theme.BG_SECONDARY).pack(anchor='w', pady=(0, 10))

        self._vars = {k: tk.StringVar() for k in
                      ['card_name', 'card_number', 'expiry', 'cvv']}

        for lbl, key, show in [
            ('Name on Card',           'card_name',   None),
            ('Card Number (16 digits)', 'card_number', None),
            ('Expiry  MM/YY',           'expiry',      None),
            ('CVV',                     'cvv',         '●'),
        ]:
            tk.Label(card, text=lbl, font=theme.LABEL_FONT,
                     fg=theme.TEXT, bg=theme.BG_SECONDARY, anchor='w').pack(fill='x', pady=(8, 2))
            e = tk.Entry(card, textvariable=self._vars[key], font=theme.BODY_FONT,
                         bd=0, relief='flat', highlightthickness=1,
                         highlightbackground=theme.BORDER, highlightcolor=theme.PRIMARY,
                         bg='white', fg=theme.TEXT, width=30)
            if show:
                e.config(show=show)
            e.pack(fill='x', ipady=7)

        tk.Label(card, textvariable=self._err_var, font=theme.SMALL_FONT,
                 fg=theme.ERROR, bg=theme.BG_SECONDARY, anchor='w').pack(fill='x', pady=(6, 0))

        tk.Button(card, text=f'Pay  ₹ {flight["price"]}', font=theme.BTN_FONT,
                  bg=theme.PRIMARY, fg='white',
                  activebackground=theme.PRIMARY_LIGHT, activeforeground='white',
                  bd=0, padx=20, pady=10, cursor='hand2',
                  command=self._submit).pack(fill='x', pady=(14, 0))

    def _submit(self):
        v  = {k: var.get().strip() for k, var in self._vars.items()}
        cn = v['card_number']
        if not all(v.values()):
            self._err_var.set('Please fill in all payment details')
            return
        if not cn.isdigit() or len(cn) != 16:
            self._err_var.set('Card number must be exactly 16 digits')
            return
        if not v['cvv'].isdigit() or len(v['cvv']) not in (3, 4):
            self._err_var.set('Invalid CVV')
            return
        self._err_var.set('')
        self._on_pay(v)

    def show_error(self, msg: str):
        self._err_var.set(msg)
