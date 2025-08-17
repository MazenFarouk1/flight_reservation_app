# reservations.py
import tkinter as tk
from tkinter import ttk, messagebox

class ReservationsPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        header = tk.Frame(self)
        header.pack(fill="x", pady=8)
        tk.Label(header, text="Reservations", font=("Arial", 16)).pack(side="left", padx=8)

        btn_new = tk.Button(header, text="New Booking", command=lambda: controller.show_frame("BookingPage"))
        btn_new.pack(side="right", padx=8)

        # Treeview
        columns = ("id", "name", "flight", "departure", "destination", "date", "seat")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=15)
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Name")
        self.tree.heading("flight", text="Flight")
        self.tree.heading("departure", text="Departure")
        self.tree.heading("destination", text="Destination")
        self.tree.heading("date", text="Date")
        self.tree.heading("seat", text="Seat")

        self.tree.column("id", width=50, anchor="center")
        self.tree.column("name", width=160)
        self.tree.column("flight", width=90, anchor="center")
        self.tree.column("departure", width=120)
        self.tree.column("destination", width=120)
        self.tree.column("date", width=100, anchor="center")
        self.tree.column("seat", width=70, anchor="center")

        self.tree.pack(padx=12, pady=6, fill="both", expand=True)

        # bind double-click to edit
        self.tree.bind("<Double-1>", self.on_double_click)

        # Buttons
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Edit", width=12, command=self.edit_selected).pack(side="left", padx=6)
        tk.Button(btn_frame, text="Delete", width=12, command=self.delete_selected).pack(side="left", padx=6)
        tk.Button(btn_frame, text="Refresh", width=12, command=self.refresh).pack(side="left", padx=6)
        tk.Button(btn_frame, text="Back", width=12, command=lambda: controller.show_frame("Homepage")).pack(side="left", padx=6)

    def on_show(self):
        # Called by main when frame is shown
        self.refresh()

    def refresh(self):
        # Clear
        for row in self.tree.get_children():
            self.tree.delete(row)
        try:
            rows = self.controller.repo.get_all()
            for r in rows:
                self.tree.insert("", "end", values=r)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load reservations:\n{e}")

    def get_selected_id(self):
        sel = self.tree.selection()
        if not sel:
            return None
        values = self.tree.item(sel[0], "values")
        if not values:
            return None
        return int(values[0])

    def edit_selected(self):
        res_id = self.get_selected_id()
        if res_id is None:
            messagebox.showwarning("Select", "Please select a reservation to edit.")
            return
        # Load edit page and pass id
        edit_frame = self.controller.frames.get("EditReservationPage")
        if edit_frame:
            edit_frame.load_reservation(res_id)
        self.controller.show_frame("EditReservationPage")

    def delete_selected(self):
        res_id = self.get_selected_id()
        if res_id is None:
            messagebox.showwarning("Select", "Please select a reservation to delete.")
            return
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this reservation?"):
            try:
                self.controller.repo.delete(res_id)
                messagebox.showinfo("Deleted", "Reservation deleted.")
                self.refresh()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete:\n{e}")

    def on_double_click(self, event):
        # same behavior as edit button
        self.edit_selected()
