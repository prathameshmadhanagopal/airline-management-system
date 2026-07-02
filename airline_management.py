import tkinter as tk
from tkinter import ttk, messagebox


flights = [
    {"Flight No": "AI101", "Source": "Chennai", "Destination": "Delhi", "Seats": 50, "Fare": 5500},
    {"Flight No": "AI202", "Source": "Mumbai", "Destination": "Bangalore", "Seats": 40, "Fare": 4500},
    {"Flight No": "AI303", "Source": "Kolkata", "Destination": "Hyderabad", "Seats": 35, "Fare": 5000},
]


bookings = []



def show_flights():
    """Display all available flights"""
    flight_list.delete(*flight_list.get_children())

    for flight in flights:
        flight_list.insert(
            "",
            tk.END,
            values=(
                flight["Flight No"],
                flight["Source"],
                flight["Destination"],
                flight["Seats"],
                f"₹{flight['Fare']}"
            )
        )


def book_ticket():
    """Book a flight ticket"""
    passenger = entry_name.get()
    flight_no = entry_flight.get().upper()

    if passenger == "" or flight_no == "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    for flight in flights:
        if flight["Flight No"] == flight_no:
            if flight["Seats"] > 0:
                flight["Seats"] -= 1

                booking = {
                    "Passenger": passenger,
                    "Flight No": flight_no,
                    "Route": f"{flight['Source']} → {flight['Destination']}",
                    "Fare": flight["Fare"]
                }

                bookings.append(booking)

                messagebox.showinfo(
                    "Booking Confirmed",
                    f"Ticket booked successfully for {passenger}!"
                )

                show_flights()
                show_bookings()
                clear_fields()
                return
            else:
                messagebox.showwarning("No Seats", "Seats are not available")
                return

    messagebox.showerror("Invalid Flight", "Flight number not found")


def cancel_ticket():
    """Cancel passenger ticket"""
    passenger = entry_name.get()
    flight_no = entry_flight.get().upper()

    for booking in bookings:
        if booking["Passenger"] == passenger and booking["Flight No"] == flight_no:
            bookings.remove(booking)

            for flight in flights:
                if flight["Flight No"] == flight_no:
                    flight["Seats"] += 1

            messagebox.showinfo("Cancelled", "Ticket cancelled successfully")
            show_flights()
            show_bookings()
            clear_fields()
            return

    messagebox.showerror("Not Found", "Booking record not found")


def show_bookings():
    """Display all booking records"""
    booking_list.delete(*booking_list.get_children())

    for booking in bookings:
        booking_list.insert(
            "",
            tk.END,
            values=(
                booking["Passenger"],
                booking["Flight No"],
                booking["Route"],
                f"₹{booking['Fare']}"
            )
        )


def clear_fields():
    """Clear input fields"""
    entry_name.delete(0, tk.END)
    entry_flight.delete(0, tk.END)



root = tk.Tk()
root.title("Airline Management System")
root.geometry("1000x650")
root.configure(bg="#d9f3ff")

heading = tk.Label(
    root,
    text="AIRLINE MANAGEMENT SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#d9f3ff",
    fg="#003366"
)
heading.pack(pady=15)



form_frame = tk.Frame(root, bg="#d9f3ff")
form_frame.pack(pady=10)

label_name = tk.Label(form_frame, text="Passenger Name:", font=("Arial", 12), bg="#d9f3ff")
label_name.grid(row=0, column=0, padx=10, pady=10)

entry_name = tk.Entry(form_frame, font=("Arial", 12), width=25)
entry_name.grid(row=0, column=1, padx=10)

label_flight = tk.Label(form_frame, text="Flight Number:", font=("Arial", 12), bg="#d9f3ff")
label_flight.grid(row=1, column=0, padx=10, pady=10)

entry_flight = tk.Entry(form_frame, font=("Arial", 12), width=25)
entry_flight.grid(row=1, column=1, padx=10)


button_frame = tk.Frame(root, bg="#d9f3ff")
button_frame.pack(pady=10)

book_btn = tk.Button(
    button_frame,
    text="Book Ticket",
    font=("Arial", 12, "bold"),
    bg="#28a745",
    fg="white",
    width=15,
    command=book_ticket
)
book_btn.grid(row=0, column=0, padx=10)

cancel_btn = tk.Button(
    button_frame,
    text="Cancel Ticket",
    font=("Arial", 12, "bold"),
    bg="#dc3545",
    fg="white",
    width=15,
    command=cancel_ticket
)
cancel_btn.grid(row=0, column=1, padx=10)

clear_btn = tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 12, "bold"),
    bg="#007bff",
    fg="white",
    width=15,
    command=clear_fields
)
clear_btn.grid(row=0, column=2, padx=10)


flight_heading = tk.Label(
    root,
    text="Available Flights",
    font=("Arial", 16, "bold"),
    bg="#323739",
    fg="#003366"
)
flight_heading.pack(pady=10)

flight_columns = ("Flight No", "Source", "Destination", "Seats", "Fare")

flight_list = ttk.Treeview(root, columns=flight_columns, show="headings", height=6)

for col in flight_columns:
    flight_list.heading(col, text=col)
    flight_list.column(col, width=150, anchor=tk.CENTER)

flight_list.pack(pady=10)


booking_heading = tk.Label(
    root,
    text="Passenger Booking Records",
    font=("Arial", 16, "bold"),
    bg="#d9f3ff",
    fg="#003366"
)
booking_heading.pack(pady=10)

booking_columns = ("Passenger", "Flight No", "Route", "Fare")

booking_list = ttk.Treeview(root, columns=booking_columns, show="headings", height=6)

for col in booking_columns:
    booking_list.heading(col, text=col)
    booking_list.column(col, width=200, anchor=tk.CENTER)

booking_list.pack(pady=10)
show_flights()
root.mainloop()
