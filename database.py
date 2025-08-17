# database.py
import sqlite3
from typing import List, Tuple, Optional

DEFAULT_DB = "flights.db"

def get_connection(db_path: str = DEFAULT_DB) -> sqlite3.Connection:
    return sqlite3.connect(db_path)

def init_db(db_path: str = DEFAULT_DB) -> None:
    conn = get_connection(db_path)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            flight_number TEXT NOT NULL,
            departure TEXT NOT NULL,
            destination TEXT NOT NULL,
            date TEXT NOT NULL,
            seat_number TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

class ReservationRepository:
    def __init__(self, db_path: str = DEFAULT_DB):
        self.db_path = db_path

    def create(self, name: str, flight_number: str, departure: str,
               destination: str, date: str, seat_number: str) -> int:
        conn = get_connection(self.db_path)
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, flight_number, departure, destination, date, seat_number))
        conn.commit()
        rowid = cur.lastrowid
        conn.close()
        return rowid

    def get_all(self) -> List[Tuple]:
        conn = get_connection(self.db_path)
        cur = conn.cursor()
        cur.execute("SELECT id, name, flight_number, departure, destination, date, seat_number FROM reservations ORDER BY id")
        rows = cur.fetchall()
        conn.close()
        return rows

    def get_by_id(self, res_id: int) -> Optional[Tuple]:
        conn = get_connection(self.db_path)
        cur = conn.cursor()
        cur.execute("SELECT id, name, flight_number, departure, destination, date, seat_number FROM reservations WHERE id = ?", (res_id,))
        row = cur.fetchone()
        conn.close()
        return row

    def update(self, res_id: int, name: str, flight_number: str, departure: str,
               destination: str, date: str, seat_number: str) -> None:
        conn = get_connection(self.db_path)
        cur = conn.cursor()
        cur.execute("""
            UPDATE reservations
            SET name = ?, flight_number = ?, departure = ?, destination = ?, date = ?, seat_number = ?
            WHERE id = ?
        """, (name, flight_number, departure, destination, date, seat_number, res_id))
        conn.commit()
        conn.close()

    def delete(self, res_id: int) -> None:
        conn = get_connection(self.db_path)
        cur = conn.cursor()
        cur.execute("DELETE FROM reservations WHERE id = ?", (res_id,))
        conn.commit()
        conn.close()
