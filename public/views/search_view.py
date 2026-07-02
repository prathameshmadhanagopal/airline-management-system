import tkinter as tk
from tkinter import ttk
from views import theme


class SearchView(tk.Frame):
    def __init__(self, parent, on_search, on_back,
                 get_from_cities, get_to_cities, get_dates):
        super().__init__(parent, bg=theme.BG)
        self._on_search      = on_search
        self._get_to_cities  = get_to_cities
        self._get_dates      = get_dates
        self._err_var        = tk.StringVar()
        self._build(on_back, get_from_cities())

    def _build(self, on_back, from_cities):
        self.pack(fill='both', expand=True)

        # ── Header ──────────────────────────────────────────────────────────
        hdr = tk.Frame(self, bg=theme.PRIMARY, padx=24, pady=14)
        hdr.pack(fill='x')
        tk.Button(hdr, text='← Back', font=theme.SMALL_FONT,
                  bg='white', fg=theme.PRIMARY, bd=0, padx=10, pady=4,
                  cursor='hand2', command=on_back).pack(side='left')
        tk.Label(hdr, text='Search Flights', font=theme.HEADING_FONT,
                 fg='white', bg=theme.PRIMARY).pack(side='left', padx=16)

        outer = tk.Frame(self, bg=theme.BG)
        outer.place(relx=0.5, rely=0.5, anchor='center')

        tk.Label(outer, text='Find Your Flight', font=theme.HEADING_FONT,
                 fg=theme.PRIMARY, bg=theme.BG).pack(pady=(0, 20))

        card = tk.Frame(outer, bg=theme.BG_SECONDARY, padx=52, pady=36,
                        highlightbackground=theme.BORDER, highlightthickness=1)
        card.pack()

        # ── StringVars ──────────────────────────────────────────────────────
        self._from_var   = tk.StringVar()
        self._to_var     = tk.StringVar()
        self._date_var   = tk.StringVar()
        self._return_var = tk.StringVar()

        # Cascade: when From changes → refresh To options; when To changes → refresh Date options
        self._from_var.trace_add('write', self._on_from_change)
        self._to_var.trace_add('write', self._on_to_change)

        # ── Combobox style ───────────────────────────────────────────────────
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('S.TCombobox',
                        fieldbackground='white',
                        background='white',
                        foreground=theme.TEXT,
                        selectbackground=theme.ACCENT,
                        selectforeground=theme.TEXT,
                        arrowcolor=theme.PRIMARY)

        grid = tk.Frame(card, bg=theme.BG_SECONDARY)
        grid.pack()

        # ── From City ────────────────────────────────────────────────────────
        tk.Label(grid, text='From City', font=theme.LABEL_FONT,
                 fg=theme.TEXT, bg=theme.BG_SECONDARY, anchor='w').grid(
            row=0, column=0, columnspan=2, sticky='w', pady=(0, 2), padx=(0, 20))
        self._from_cb = ttk.Combobox(grid, textvariable=self._from_var,
                                     values=from_cities, state='readonly',
                                     font=theme.BODY_FONT, width=22,
                                     style='S.TCombobox')
        self._from_cb.grid(row=1, column=0, columnspan=2,
                           sticky='ew', ipady=5, padx=(0, 20))

        # ── To City ──────────────────────────────────────────────────────────
        tk.Label(grid, text='To City', font=theme.LABEL_FONT,
                 fg=theme.TEXT, bg=theme.BG_SECONDARY, anchor='w').grid(
            row=0, column=2, columnspan=2, sticky='w', pady=(0, 2))
        self._to_cb = ttk.Combobox(grid, textvariable=self._to_var,
                                   values=[], state='disabled',
                                   font=theme.BODY_FONT, width=22,
                                   style='S.TCombobox')
        self._to_cb.grid(row=1, column=2, columnspan=2, sticky='ew', ipady=5)

        # ── Travel Date ──────────────────────────────────────────────────────
        tk.Label(grid, text='Travel Date', font=theme.LABEL_FONT,
                 fg=theme.TEXT, bg=theme.BG_SECONDARY, anchor='w').grid(
            row=2, column=0, columnspan=2, sticky='w', pady=(18, 2), padx=(0, 20))
        self._date_cb = ttk.Combobox(grid, textvariable=self._date_var,
                                     values=[], state='disabled',
                                     font=theme.BODY_FONT, width=22,
                                     style='S.TCombobox')
        self._date_cb.grid(row=3, column=0, columnspan=2,
                           sticky='ew', ipady=5, padx=(0, 20))

        # ── Return Date (optional) ───────────────────────────────────────────
        tk.Label(grid, text='Return Date  (optional)', font=theme.LABEL_FONT,
                 fg=theme.TEXT, bg=theme.BG_SECONDARY, anchor='w').grid(
            row=2, column=2, columnspan=2, sticky='w', pady=(18, 2))
        self._return_cb = ttk.Combobox(grid, textvariable=self._return_var,
                                       values=[], state='disabled',
                                       font=theme.BODY_FONT, width=22,
                                       style='S.TCombobox')
        self._return_cb.grid(row=3, column=2, columnspan=2, sticky='ew', ipady=5)

        # ── Error + Search button ────────────────────────────────────────────
        tk.Label(card, textvariable=self._err_var, font=theme.SMALL_FONT,
                 fg=theme.ERROR, bg=theme.BG_SECONDARY, anchor='w').pack(fill='x', pady=(14, 0))

        tk.Button(card, text='Search Flights', font=theme.BTN_FONT,
                  bg=theme.PRIMARY, fg='white',
                  activebackground=theme.PRIMARY_LIGHT, activeforeground='white',
                  bd=0, padx=28, pady=10, cursor='hand2',
                  command=self._submit).pack(pady=(16, 0))

    # ── Cascade callbacks ────────────────────────────────────────────────────

    def _on_from_change(self, *_):
        from_city = self._from_var.get()
        to_opts   = self._get_to_cities(from_city)

        self._to_var.set('')
        self._date_var.set('')
        self._return_var.set('')

        self._to_cb.config(values=to_opts, state='readonly' if to_opts else 'disabled')
        self._date_cb.config(values=[], state='disabled')
        self._return_cb.config(values=[], state='disabled')

    def _on_to_change(self, *_):
        from_city = self._from_var.get()
        to_city   = self._to_var.get()
        if not to_city:
            return

        date_opts = self._get_dates(from_city, to_city)
        # Return dates: flights going the reverse direction on any date
        ret_opts  = self._get_dates(to_city, from_city)

        self._date_var.set('')
        self._return_var.set('')

        self._date_cb.config(values=date_opts, state='readonly' if date_opts else 'disabled')
        self._return_cb.config(values=[''] + ret_opts,
                               state='readonly' if ret_opts else 'disabled')

    # ── Submit ───────────────────────────────────────────────────────────────

    def _submit(self):
        self._err_var.set('')
        self._on_search(
            self._from_var.get().strip(),
            self._to_var.get().strip(),
            self._date_var.get().strip(),
            self._return_var.get().strip(),
        )

    def show_error(self, msg: str):
        self._err_var.set(msg)
