# main.py
import tkinter as tk
from database import init_db, ReservationRepository
from Home import Homepage
from booking import BookingPage
from Reservation import ReservationsPage
from edit_reservation import EditReservationPage

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Flight Reservation System")
        self.geometry("900x520")
        self.resizable(False, False)

        # Initialize DB and repository
        init_db()
        self.repo = ReservationRepository()   # shared repository instance

        container = tk.Frame(self)
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        for Page in (Homepage, BookingPage, ReservationsPage, EditReservationPage):
            page_name = Page.__name__
            frame = Page(parent=container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("Homepage")

    def show_frame(self, page_name: str):
        frame = self.frames[page_name]
        # if frame has an "on_show" hook, call it (useful for refresh)
        if hasattr(frame, "on_show"):
            try:
                frame.on_show()
            except Exception:
                pass
        frame.tkraise()

if __name__ == "__main__":
    app = App()
    app.mainloop()
