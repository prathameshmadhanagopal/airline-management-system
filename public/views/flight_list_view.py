import tkinter as tk
from tkinter import ttk
from views import theme


class FlightListView(tk.Frame):
    def __init__(self, parent, flights, search_params, on_select, on_back):
        super().__init__(parent, bg=theme.BG)
        self._flights = flights
        self._build(search_params, on_select, on_back)

    def _build(self, search_params, on_select, on_back):
        self.pack(fill='both', expand=True)

        hdr = tk.Frame(self, bg=theme.PRIMARY, padx=24, pady=14)
        hdr.pack(fill='x')
        tk.Button(hdr, text='← Back', font=theme.SMALL_FONT,
                  bg='white', fg=theme.PRIMARY, bd=0, padx=10, pady=4,
                  cursor='hand2', command=on_back).pack(side='left')
        tk.Label(hdr, text='Available Flights', font=theme.HEADING_FONT,
                 fg='white', bg=theme.PRIMARY).pack(side='left', padx=16)

        body = tk.Frame(self, bg=theme.BG, padx=36, pady=20)
        body.pack(fill='both', expand=True)

        from_c, to_c, date, ret = search_params
        route = f'{from_c}  →  {to_c}     {date}'
        if ret:
            route += f'   /   Return: {ret}'
        tk.Label(body, text=route, font=theme.HEADING_FONT,
                 fg=theme.PRIMARY, bg=theme.BG).pack(anchor='w', pady=(0, 16))

        cols = ('Airline', 'Flight No.', 'Departure', 'Arrival', 'Duration', 'Price (₹)', 'Seats Left')
        style = ttk.Style()
        style.configure('FL.Treeview', background=theme.BG, fieldbackground=theme.BG,
                        foreground=theme.TEXT, font=theme.BODY_FONT, rowheight=32)
        style.configure('FL.Treeview.Heading', background=theme.PRIMARY,
                        foreground='white', font=theme.LABEL_FONT)
        style.map('FL.Treeview', background=[('selected', theme.ACCENT)])

        frm = tk.Frame(body, bg=theme.BG)
        frm.pack(fill='both', expand=True)

        tree = ttk.Treeview(frm, columns=cols, show='headings',
                            style='FL.Treeview', selectmode='browse')
        vsb = ttk.Scrollbar(frm, orient='vertical', command=tree.yview)
        tree.configure(yscrollcommand=vsb.set)
        vsb.pack(side='right', fill='y')
        tree.pack(fill='both', expand=True)

        widths = [130, 90, 90, 90, 90, 90, 80]
        for col, w in zip(cols, widths):
            tree.heading(col, text=col)
            tree.column(col, width=w, anchor='center')

        for f in self._flights:
            tree.insert('', 'end', values=(
                f['airline'], f['flight_number'],
                f['departure_time'], f['arrival_time'],
                f['duration'], f'₹ {f["price"]}',
                f['available_seats'],
            ))

        hint = tk.Label(body, text='Double-click a row to select the flight',
                        font=theme.SMALL_FONT, fg=theme.TEXT_MUTED, bg=theme.BG)
        hint.pack(pady=(10, 0))

        tree.bind('<Double-1>', lambda _: self._on_double(tree, on_select))

    def _on_double(self, tree, on_select):
        sel = tree.selection()
        if sel:
            on_select(self._flights[tree.index(sel[0])])
