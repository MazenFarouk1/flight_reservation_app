import unittest
import os
from database import init_db, ReservationRepository

TEST_DB = "test_flights.db"

class TestReservationRepository(unittest.TestCase):
    def setUp(self):
        # Initialize test DB
        init_db(TEST_DB)
        self.repo = ReservationRepository(TEST_DB)

    def tearDown(self):
        # Delete test DB after each test
        if os.path.exists(TEST_DB):
            os.remove(TEST_DB)

    def test_add_and_get_reservation(self):
        self.repo.add_reservation("John Doe", "FL123", "Cairo", "Paris", "2025-09-01", "12A")
        rows = self.repo.get_all_reservations()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][1], "John Doe")

    def test_update_reservation(self):
        self.repo.add_reservation("John Doe", "FL123", "Cairo", "Paris", "2025-09-01", "12A")
        rows = self.repo.get_all_reservations()
        res_id = rows[0][0]
        self.repo.update_reservation(res_id, "Jane Doe", "FL124", "London", "Rome", "2025-09-02", "14B")
        updated = self.repo.get_reservation_by_id(res_id)
        self.assertEqual(updated[1], "Jane Doe")
        self.assertEqual(updated[2], "FL124")

    def test_delete_reservation(self):
        self.repo.add_reservation("John Doe", "FL123", "Cairo", "Paris", "2025-09-01", "12A")
        rows = self.repo.get_all_reservations()
        res_id = rows[0][0]
        self.repo.delete_reservation(res_id)
        rows_after = self.repo.get_all_reservations()
        self.assertEqual(len(rows_after), 0)

if __name__ == '__main__':
    unittest.main()
