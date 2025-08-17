# edit_reservation.py
import tkinter as tk
from tkinter import messagebox
import re

class EditReservationPage(tk.Frame):
    DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.current_id = None

        tk.Label(self, text="Edit Reservation", font=("Arial", 18)).pack(pady=12)

        form = tk.Frame(self)
        form.pack(pady=8)

        self.vars = {}
        fields = [("Name", 30), ("Flight Number", 15), ("Departure", 15),
                  ("Destination", 15), ("Date (YYYY-MM-DD)", 15), ("Seat Number", 10)]
        for i, (label, width) in enumerate(fields):
            tk.Label(form, text=label, width=18, anchor="w").grid(row=i, column=0, padx=6, pady=6)
            v = tk.StringVar()
            entry = tk.Entry(form, textvariable=v, width=width)
            entry.grid(row=i, column=1, padx=6, pady=6)
            key = label.split()[0] if " " in label else label
            self.vars[key] = v

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=12)
        tk.Button(btn_frame, text="Update", width=12, command=self.update_reservation).pack(side="left", padx=6)
        tk.Button(btn_frame, text="Back to List", width=12, command=lambda: controller.show_frame("ReservationsPage")).pack(side="left", padx=6)

    def load_reservation(self, res_id: int):
        row = self.controller.repo.get_by_id(res_id)
        if not row:
            messagebox.showerror("Error", "Reservation not found.")
            return
        # row: (id, name, flight_number, departure, destination, date, seat_number)
        self.current_id = row[0]
        self.vars["Name"].set(row[1])
        self.vars["Flight"].set(row[2])
        self.vars["Departure"].set(row[3])
        self.vars["Destination"].set(row[4])
        self.vars["Date"].set(row[5])
        self.vars["Seat"].set(row[6])

    def validate(self, name, flight, departure, destination, date, seat):
        if not all([name.strip(), flight.strip(), departure.strip(), destination.strip(), date.strip(), seat.strip()]):
            return False, "All fields are required."
        if not self.DATE_RE.match(date.strip()):
            return False, "Date must be in YYYY-MM-DD format."
        return True, ""

    def update_reservation(self):
        if self.current_id is None:
            messagebox.showerror("Error", "No reservation loaded for editing.")
            return

        name = self.vars["Name"].get().strip()
        flight = self.vars["Flight"].get().strip()
        departure = self.vars["Departure"].get().strip()
        destination = self.vars["Destination"].get().strip()
        date = self.vars["Date"].get().strip()
        seat = self.vars["Seat"].get().strip()

        valid, msg = self.validate(name, flight, departure, destination, date, seat)
        if not valid:
            messagebox.showerror("Validation Error", msg)
            return

        try:
            self.controller.repo.update(self.current_id, name, flight, departure, destination, date, seat)
            messagebox.showinfo("Success", "Reservation updated.")
            # Return to list and refresh it
            self.controller.show_frame("ReservationsPage")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update reservation:\n{e}")
