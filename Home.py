import tkinter as tk

class Homepage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        tk.Label(self, text="Welcome to Flight Reservation System", font=("Arial", 16)).pack(pady=20)
        tk.Button(self, text="Book Flight", width=20,
                  command=lambda: controller.show_frame("BookingPage")).pack(pady=10)
        tk.Button(self, text="View Reservations", width=20,
                  command=lambda: controller.show_frame("ReservationsPage")).pack(pady=10)
