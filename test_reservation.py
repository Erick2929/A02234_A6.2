"""Unit tests for the Reservation class."""
# pylint: disable=protected-access,invalid-name
import unittest
import os
from reservation import Reservation
from hotel import Hotel
from customer import Customer


class TestReservation(unittest.TestCase):
    """Test cases for Reservation class."""

    def setUp(self):
        """Set up test fixtures."""
        # Set up test file paths
        Hotel.DATA_FILE = "data/test_hotels.json"
        Customer.DATA_FILE = "data/test_customers.json"

        self.reservation = Reservation()
        self.reservation.DATA_FILE = "data/test_reservations.json"
        self.reservation.reservations = {}

        # Clear and set up hotel manager
        self.reservation.hotel_manager.hotels = {}
        self.reservation.hotel_manager.DATA_FILE = "data/test_hotels.json"

        # Clear and set up customer manager
        self.reservation.customer_manager.customers = {}
        cust_file = "data/test_customers.json"
        self.reservation.customer_manager.DATA_FILE = cust_file

        # Create test data
        self.reservation.hotel_manager.create_hotel(
            "H001", "Test Hotel", "City", 5
        )
        self.reservation.customer_manager.create_customer(
            "C001", "John Doe", "john@email.com"
        )

    def tearDown(self):
        """Clean up test files."""
        test_files = [
            "data/test_hotels.json",
            "data/test_customers.json",
            "data/test_reservations.json"
        ]
        for file in test_files:
            if os.path.exists(file):
                os.remove(file)

    # Positive test cases
    def test_create_reservation_successfully(self):
        """Test creating a reservation with valid data."""
        result = self.reservation.create_reservation("C001", "H001")
        self.assertIsNotNone(result)
        self.assertEqual(result["customer_id"], "C001")
        self.assertEqual(result["hotel_id"], "H001")

    def test_cancel_reservation_successfully(self):
        """Test cancelling an existing reservation."""
        reservation = self.reservation.create_reservation("C001", "H001")
        reservation_id = reservation["reservation_id"]
        result = self.reservation.cancel_reservation(reservation_id)
        self.assertTrue(result)
        self.assertNotIn(reservation_id, self.reservation.reservations)

    def test_create_multiple_reservations(self):
        """Test creating multiple reservations."""
        self.reservation.customer_manager.create_customer(
            "C002", "Jane Doe", "jane@email.com"
        )
        result1 = self.reservation.create_reservation("C001", "H001")
        result2 = self.reservation.create_reservation("C002", "H001")
        self.assertIsNotNone(result1)
        self.assertIsNotNone(result2)
        self.assertEqual(len(self.reservation.reservations), 2)

    def test_reservation_decreases_available_rooms(self):
        """Test that reservation decreases available rooms."""
        hotels = self.reservation.hotel_manager.hotels
        initial_reserved = hotels["H001"]["reserved_rooms"]
        self.reservation.create_reservation("C001", "H001")
        new_reserved = hotels["H001"]["reserved_rooms"]
        self.assertEqual(new_reserved, initial_reserved + 1)

    def test_cancel_reservation_increases_available_rooms(self):
        """Test that cancellation increases available rooms."""
        reservation = self.reservation.create_reservation("C001", "H001")
        hotels = self.reservation.hotel_manager.hotels
        reserved_after_create = hotels["H001"]["reserved_rooms"]
        self.reservation.cancel_reservation(reservation["reservation_id"])
        reserved_after_cancel = hotels["H001"]["reserved_rooms"]
        self.assertEqual(reserved_after_cancel, reserved_after_create - 1)

    # Negative test cases
    def test_create_reservation_invalid_customer(self):
        """Test creating reservation with invalid customer fails."""
        result = self.reservation.create_reservation("INVALID", "H001")
        self.assertIsNone(result)

    def test_create_reservation_invalid_hotel(self):
        """Test creating reservation with invalid hotel fails."""
        result = self.reservation.create_reservation("C001", "INVALID")
        self.assertIsNone(result)

    def test_create_reservation_no_rooms_available(self):
        """Test creating reservation when no rooms available fails."""
        # Reserve all 5 rooms
        for i in range(5):
            self.reservation.customer_manager.create_customer(
                f"C{i+10}", f"Customer {i}", f"c{i}@email.com"
            )
            self.reservation.create_reservation(f"C{i+10}", "H001")

        # Try to reserve one more
        self.reservation.customer_manager.create_customer(
            "C100", "Extra Customer", "extra@email.com"
        )
        result = self.reservation.create_reservation("C100", "H001")
        self.assertIsNone(result)

    def test_cancel_nonexistent_reservation(self):
        """Test cancelling a non-existent reservation fails."""
        result = self.reservation.cancel_reservation("INVALID")
        self.assertFalse(result)

    def test_load_invalid_json(self):
        """Test loading invalid JSON data handles error."""
        os.makedirs("data", exist_ok=True)
        with open("data/test_reservations.json", 'w', encoding='utf-8') as f:
            f.write("invalid json data")
        reservation = Reservation()
        reservation.DATA_FILE = "data/test_reservations.json"
        reservation._load_from_file()
        self.assertEqual(reservation.reservations, {})


if __name__ == '__main__':
    unittest.main()
