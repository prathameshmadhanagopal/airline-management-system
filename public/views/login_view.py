import tkinter as tk
from views import theme


class LoginView(tk.Frame):
    def __init__(self, parent, on_login, on_goto_signup):
        super().__init__(parent, bg=theme.BG)
        self._on_login = on_login
        self._err_var  = tk.StringVar()
        self._build(on_goto_signup)

    def _build(self, on_goto_signup):
        self.pack(fill='both', expand=True)

        outer = tk.Frame(self, bg=theme.BG)
        outer.place(relx=0.5, rely=0.5, anchor='center')

        tk.Label(outer, text='✈  Airline Booking', font=theme.TITLE_FONT,
                 fg=theme.PRIMARY, bg=theme.BG).pack(pady=(0, 4))
        tk.Label(outer, text='Sign in to your account', font=theme.BODY_FONT,
                 fg=theme.TEXT_MUTED, bg=theme.BG).pack(pady=(0, 24))

        card = tk.Frame(outer, bg=theme.BG_SECONDARY, padx=44, pady=36,
                        highlightbackground=theme.BORDER, highlightthickness=1)
        card.pack()

        self._email_var = tk.StringVar()
        self._pw_var    = tk.StringVar()

        self._field(card, 'Email address', self._email_var)
        self._field(card, 'Password', self._pw_var, show='●')

        tk.Label(card, textvariable=self._err_var, font=theme.SMALL_FONT,
                 fg=theme.ERROR, bg=theme.BG_SECONDARY, anchor='w').pack(fill='x', pady=(6, 0))

        tk.Button(card, text='Sign In', font=theme.BTN_FONT,
                  bg=theme.PRIMARY, fg='white',
                  activebackground=theme.PRIMARY_LIGHT, activeforeground='white',
                  bd=0, padx=20, pady=10, cursor='hand2',
                  command=self._submit).pack(fill='x', pady=(14, 0))

        link_row = tk.Frame(outer, bg=theme.BG)
        link_row.pack(pady=(18, 0))
        tk.Label(link_row, text="Don't have an account? ", font=theme.SMALL_FONT,
                 fg=theme.TEXT_MUTED, bg=theme.BG).pack(side='left')
        lnk = tk.Label(link_row, text='Create account',
                        font=(theme.SMALL_FONT[0], 10, 'underline'),
                        fg=theme.PRIMARY_LIGHT, bg=theme.BG, cursor='hand2')
        lnk.pack(side='left')
        lnk.bind('<Button-1>', lambda _: on_goto_signup())

    def _field(self, parent, label, var, show=None):
        tk.Label(parent, text=label, font=theme.LABEL_FONT,
                 fg=theme.TEXT, bg=theme.BG_SECONDARY, anchor='w').pack(fill='x', pady=(10, 2))
        e = tk.Entry(parent, textvariable=var, font=theme.BODY_FONT,
                     bd=0, relief='flat', highlightthickness=1,
                     highlightbackground=theme.BORDER, highlightcolor=theme.PRIMARY,
                     bg='white', fg=theme.TEXT, insertbackground=theme.TEXT, width=30)
        if show:
            e.config(show=show)
        e.pack(fill='x', ipady=7)

    def _submit(self):
        self._err_var.set('')
        self._on_login(self._email_var.get().strip(), self._pw_var.get())

    def show_error(self, msg: str):
        self._err_var.set(msg)
