# booking.py
import tkinter as tk
from tkinter import messagebox
import re

class BookingPage(tk.Frame):
    DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")  # YYYY-MM-DD

    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        tk.Label(self, text="Book a Flight", font=("Arial", 18)).pack(pady=14)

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
            self.vars[label.split()[0] if " " in label else label] = v

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=14)
        tk.Button(btn_frame, text="Save", width=12, command=self.save_reservation).pack(side="left", padx=6)
        tk.Button(btn_frame, text="Cancel", width=12, command=lambda: controller.show_frame("Homepage")).pack(side="left", padx=6)

    def validate(self, data: dict) -> (bool, str): # type: ignore
        # non-empty
        for k, v in data.items():
            if not v.strip():
                return False, f"Field '{k}' is required."

        # date simple format check
        date_val = data.get("Date", "")
        if not self.DATE_RE.match(date_val):
            return False, "Date must be in YYYY-MM-DD format."

        return True, ""

    def save_reservation(self):
        data = {
            "Name": self.vars["Name"].get().strip(),
            "FlightNumber": self.vars["Flight"].get().strip() if "Flight" in self.vars else self.vars.get("Flight Number", tk.StringVar()).get().strip(),
            "Flight": self.vars.get("Flight", self.vars.get("Flight Number", tk.StringVar())).get().strip(),
            "Departure": self.vars["Departure"].get().strip(),
            "Destination": self.vars["Destination"].get().strip(),
            "Date": self.vars["Date"].get().strip() if "Date" in self.vars else self.vars.get("Date (YYYY-MM-DD)", tk.StringVar()).get().strip(),
            "SeatNumber": self.vars["Seat"].get().strip() if "Seat" in self.vars else self.vars.get("Seat Number", tk.StringVar()).get().strip()
        }

        # Normalize keys used for DB insertion
        name = data["Name"]
        flight_number = data["Flight"] or data["FlightNumber"]
        departure = data["Departure"]
        destination = data["Destination"]
        date = data["Date"]
        seat = data["SeatNumber"]

        valid, msg = self.validate({"Name": name, "Flight": flight_number, "Departure": departure,
                                   "Destination": destination, "Date": date, "Seat": seat})
        if not valid:
            messagebox.showerror("Validation Error", msg)
            return

        try:
            repo = self.controller.repo
            repo.create(name, flight_number, departure, destination, date, seat)
            messagebox.showinfo("Success", "Reservation saved.")
            # Clear fields
            for v in self.vars.values():
                v.set("")
            # show list so user can see it
            self.controller.show_frame("ReservationsPage")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save reservation:\n{e}")
