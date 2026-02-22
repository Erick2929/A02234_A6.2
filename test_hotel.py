"""Unit tests for the Hotel class."""
# pylint: disable=protected-access,invalid-name
import unittest
import os
from hotel import Hotel


class TestHotel(unittest.TestCase):
    """Test cases for Hotel class."""

    def setUp(self):
        """Set up test fixtures."""
        self.hotel = Hotel()
        self.hotel.DATA_FILE = "data/test_hotels.json"
        self.hotel.hotels = {}

    def tearDown(self):
        """Clean up test files."""
        if os.path.exists("data/test_hotels.json"):
            os.remove("data/test_hotels.json")

    # Positive test cases
    def test_create_hotel_successfully(self):
        """Test creating a hotel with valid data."""
        result = self.hotel.create_hotel("H001", "Hotel Test", "City", 10)
        self.assertIsNotNone(result)
        self.assertEqual(result["name"], "Hotel Test")
        self.assertEqual(result["rooms"], 10)

    def test_delete_hotel_successfully(self):
        """Test deleting an existing hotel."""
        self.hotel.create_hotel("H001", "Hotel Test", "City", 10)
        result = self.hotel.delete_hotel("H001")
        self.assertTrue(result)
        self.assertNotIn("H001", self.hotel.hotels)

    def test_display_hotel_info(self):
        """Test displaying hotel information."""
        self.hotel.create_hotel("H001", "Hotel Test", "City", 10)
        result = self.hotel.display_hotel_info("H001")
        self.assertIsNotNone(result)
        self.assertEqual(result["hotel_id"], "H001")

    def test_modify_hotel_info(self):
        """Test modifying hotel information."""
        self.hotel.create_hotel("H001", "Hotel Test", "City", 10)
        result = self.hotel.modify_hotel_info("H001", name="New Name")
        self.assertIsNotNone(result)
        self.assertEqual(result["name"], "New Name")

    def test_reserve_room_successfully(self):
        """Test reserving a room when available."""
        self.hotel.create_hotel("H001", "Hotel Test", "City", 10)
        result = self.hotel.reserve_room("H001")
        self.assertTrue(result)
        self.assertEqual(self.hotel.hotels["H001"]["reserved_rooms"], 1)

    def test_cancel_reservation_successfully(self):
        """Test cancelling a reservation."""
        self.hotel.create_hotel("H001", "Hotel Test", "City", 10)
        self.hotel.reserve_room("H001")
        result = self.hotel.cancel_reservation("H001")
        self.assertTrue(result)
        self.assertEqual(self.hotel.hotels["H001"]["reserved_rooms"], 0)

    # Negative test cases
    def test_create_hotel_duplicate_id(self):
        """Test creating a hotel with duplicate ID fails."""
        self.hotel.create_hotel("H001", "Hotel Test", "City", 10)
        result = self.hotel.create_hotel("H001", "Another Hotel", "City", 5)
        self.assertIsNone(result)

    def test_create_hotel_invalid_rooms(self):
        """Test creating a hotel with negative rooms fails."""
        result = self.hotel.create_hotel("H001", "Hotel Test", "City", -5)
        self.assertIsNone(result)

    def test_delete_nonexistent_hotel(self):
        """Test deleting a non-existent hotel fails."""
        result = self.hotel.delete_hotel("INVALID")
        self.assertFalse(result)

    def test_display_nonexistent_hotel(self):
        """Test displaying a non-existent hotel fails."""
        result = self.hotel.display_hotel_info("INVALID")
        self.assertIsNone(result)

    def test_modify_nonexistent_hotel(self):
        """Test modifying a non-existent hotel fails."""
        result = self.hotel.modify_hotel_info("INVALID", name="New Name")
        self.assertIsNone(result)

    def test_reserve_room_no_availability(self):
        """Test reserving a room when none available fails."""
        self.hotel.create_hotel("H001", "Hotel Test", "City", 1)
        self.hotel.reserve_room("H001")
        result = self.hotel.reserve_room("H001")
        self.assertFalse(result)

    def test_reserve_room_invalid_hotel(self):
        """Test reserving a room in non-existent hotel fails."""
        result = self.hotel.reserve_room("INVALID")
        self.assertFalse(result)

    def test_cancel_reservation_no_reservations(self):
        """Test cancelling when no reservations fails."""
        self.hotel.create_hotel("H001", "Hotel Test", "City", 10)
        result = self.hotel.cancel_reservation("H001")
        self.assertFalse(result)

    def test_cancel_reservation_invalid_hotel(self):
        """Test cancelling in non-existent hotel fails."""
        result = self.hotel.cancel_reservation("INVALID")
        self.assertFalse(result)

    def test_modify_rooms_less_than_reserved(self):
        """Test setting rooms less than reserved fails."""
        self.hotel.create_hotel("H001", "Hotel Test", "City", 10)
        self.hotel.reserve_room("H001")
        self.hotel.reserve_room("H001")
        result = self.hotel.modify_hotel_info("H001", rooms=1)
        self.assertIsNone(result)

    def test_load_invalid_json(self):
        """Test loading invalid JSON data handles error."""
        os.makedirs("data", exist_ok=True)
        with open("data/test_hotels.json", 'w', encoding='utf-8') as f:
            f.write("invalid json data")
        hotel = Hotel()
        hotel.DATA_FILE = "data/test_hotels.json"
        hotel._load_from_file()
        self.assertEqual(hotel.hotels, {})


if __name__ == '__main__':
    unittest.main()
