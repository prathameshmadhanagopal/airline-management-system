import tkinter as tk
from tkinter import ttk, messagebox
from views import theme


class MainView(tk.Frame):
    def __init__(self, parent, flights, on_add, on_remove):
        super().__init__(parent, bg=theme.BG)
        self._flights   = flights
        self._on_remove = on_remove
        self._build(on_add)

    def _build(self, on_add):
        self.pack(fill='both', expand=True)

        # ── Header ─────────────────────────────────────────────────────────
        hdr = tk.Frame(self, bg=theme.PRIMARY, padx=24, pady=14)
        hdr.pack(fill='x')
        tk.Label(hdr, text='✈  Airline Feeding', font=theme.HEADING_FONT,
                 fg='white', bg=theme.PRIMARY).pack(side='left')
        tk.Label(hdr, text='Admin Panel', font=theme.BODY_FONT,
                 fg='#B3D4F5', bg=theme.PRIMARY).pack(side='left', padx=20)
        tk.Button(hdr, text='+ Add Flight', font=theme.BTN_FONT,
                  bg='white', fg=theme.PRIMARY,
                  activebackground=theme.ACCENT, activeforeground=theme.PRIMARY,
                  bd=0, padx=16, pady=6, cursor='hand2',
                  command=on_add).pack(side='right')

        # ── Body ───────────────────────────────────────────────────────────
        body = tk.Frame(self, bg=theme.BG, padx=36, pady=20)
        body.pack(fill='both', expand=True)

        top = tk.Frame(body, bg=theme.BG)
        top.pack(fill='x', pady=(0, 14))
        tk.Label(top, text='Flight Schedule', font=theme.HEADING_FONT,
                 fg=theme.TEXT, bg=theme.BG).pack(side='left')
        tk.Label(top, text=f'{len(self._flights)} flight(s) listed',
                 font=theme.SMALL_FONT, fg=theme.TEXT_MUTED, bg=theme.BG).pack(side='right')

        # ── Treeview ───────────────────────────────────────────────────────
        cols = ('Flight No.', 'Airline', 'From', 'To', 'Date',
                'Dep.', 'Arr.', 'Duration', 'Price (₹)', 'Total', 'Avail.')
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('A.Treeview', background=theme.BG, fieldbackground=theme.BG,
                        foreground=theme.TEXT, font=theme.BODY_FONT, rowheight=30)
        style.configure('A.Treeview.Heading', background=theme.PRIMARY,
                        foreground='white', font=theme.LABEL_FONT)
        style.map('A.Treeview', background=[('selected', theme.ACCENT)])

        frm = tk.Frame(body, bg=theme.BG)
        frm.pack(fill='both', expand=True)

        self._tree = ttk.Treeview(frm, columns=cols, show='headings',
                                   style='A.Treeview', selectmode='browse')
        vsb = ttk.Scrollbar(frm, orient='vertical', command=self._tree.yview)
        hsb = ttk.Scrollbar(frm, orient='horizontal', command=self._tree.xview)
        self._tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        vsb.pack(side='right', fill='y')
        hsb.pack(side='bottom', fill='x')
        self._tree.pack(fill='both', expand=True)

        widths = [85, 110, 100, 100, 90, 65, 65, 80, 80, 60, 60]
        for col, w in zip(cols, widths):
            self._tree.heading(col, text=col)
            self._tree.column(col, width=w, anchor='center', minwidth=w)

        for f in self._flights:
            self._tree.insert('', 'end', iid=f['flight_id'], values=(
                f['flight_number'], f['airline'], f['from_city'], f['to_city'],
                f['date'], f['departure_time'], f['arrival_time'],
                f['duration'], f['price'], f['total_seats'], f['available_seats'],
            ))

        if not self._flights:
            tk.Label(body,
                     text='No flights listed yet. Click "+ Add Flight" to add one.',
                     font=theme.BODY_FONT, fg=theme.TEXT_MUTED, bg=theme.BG).pack(pady=16)

        # ── Remove button bar ───────────────────────────────────────────────
        bar = tk.Frame(body, bg=theme.BG)
        bar.pack(fill='x', pady=(14, 0))
        tk.Label(bar, text='Select a row then click Remove to delete a flight.',
                 font=theme.SMALL_FONT, fg=theme.TEXT_MUTED, bg=theme.BG).pack(side='left')
        tk.Button(bar, text='Remove Selected', font=theme.BTN_FONT,
                  bg='#C62828', fg='white',
                  activebackground='#B71C1C', activeforeground='white',
                  bd=0, padx=16, pady=7, cursor='hand2',
                  command=self._remove_selected).pack(side='right')

    def _remove_selected(self):
        sel = self._tree.selection()
        if not sel:
            messagebox.showwarning('No Selection', 'Please select a flight row first.')
            return
        flight_id  = sel[0]
        flight_num = self._tree.item(flight_id)['values'][0]
        if messagebox.askyesno('Confirm Removal',
                               f'Remove flight  {flight_num}?  This cannot be undone.'):
            self._on_remove(flight_id)
