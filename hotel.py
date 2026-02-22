"""
Hotel management module for the reservation system.
Provides CRUD operations for hotels with JSON persistence.
"""
import json
import os


class Hotel:
    """Class to manage hotel operations with file persistence."""

    DATA_FILE = "data/hotels.json"

    def __init__(self):
        """Initialize Hotel manager and load existing data."""
        self.hotels = {}
        self._load_from_file()

    def _load_from_file(self):
        """Load hotels data from JSON file."""
        if os.path.exists(self.DATA_FILE):
            try:
                with open(self.DATA_FILE, 'r', encoding='utf-8') as file:
                    self.hotels = json.load(file)
            except json.JSONDecodeError as e:
                print(f"Error: Invalid JSON in {self.DATA_FILE}: {e}")
                self.hotels = {}
            except IOError as e:
                print(f"Error reading file {self.DATA_FILE}: {e}")
                self.hotels = {}

    def _save_to_file(self):
        """Save hotels data to JSON file."""
        os.makedirs(os.path.dirname(self.DATA_FILE), exist_ok=True)
        try:
            with open(self.DATA_FILE, 'w', encoding='utf-8') as file:
                json.dump(self.hotels, file, indent=2)
        except IOError as e:
            print(f"Error writing file {self.DATA_FILE}: {e}")

    def create_hotel(self, hotel_id, name, location, rooms):
        """
        Create a new hotel.

        Args:
            hotel_id: Unique identifier for the hotel
            name: Hotel name
            location: Hotel location
            rooms: Total number of rooms

        Returns:
            dict: Created hotel data or None if failed
        """
        if hotel_id in self.hotels:
            print(f"Error: Hotel with ID '{hotel_id}' already exists.")
            return None

        if not isinstance(rooms, int) or rooms < 0:
            print("Error: Rooms must be a non-negative integer.")
            return None

        hotel = {
            "hotel_id": hotel_id,
            "name": name,
            "location": location,
            "rooms": rooms,
            "reserved_rooms": 0
        }
        self.hotels[hotel_id] = hotel
        self._save_to_file()
        print(f"Hotel '{name}' created successfully.")
        return hotel

    def delete_hotel(self, hotel_id):
        """
        Delete a hotel by ID.

        Args:
            hotel_id: ID of the hotel to delete

        Returns:
            bool: True if deleted, False otherwise
        """
        if hotel_id not in self.hotels:
            print(f"Error: Hotel with ID '{hotel_id}' not found.")
            return False

        del self.hotels[hotel_id]
        self._save_to_file()
        print(f"Hotel '{hotel_id}' deleted successfully.")
        return True

    def display_hotel_info(self, hotel_id):
        """
        Display hotel information.

        Args:
            hotel_id: ID of the hotel to display

        Returns:
            dict: Hotel data or None if not found
        """
        if hotel_id not in self.hotels:
            print(f"Error: Hotel with ID '{hotel_id}' not found.")
            return None

        hotel = self.hotels[hotel_id]
        available = hotel["rooms"] - hotel["reserved_rooms"]
        print(f"Hotel ID: {hotel['hotel_id']}")
        print(f"Name: {hotel['name']}")
        print(f"Location: {hotel['location']}")
        print(f"Total Rooms: {hotel['rooms']}")
        print(f"Available Rooms: {available}")
        return hotel

    def modify_hotel_info(self, hotel_id, name=None,
                          location=None, rooms=None):
        """
        Modify hotel information.

        Args:
            hotel_id: ID of the hotel to modify
            name: New name (optional)
            location: New location (optional)
            rooms: New room count (optional)

        Returns:
            dict: Updated hotel data or None if failed
        """
        if hotel_id not in self.hotels:
            print(f"Error: Hotel with ID '{hotel_id}' not found.")
            return None

        hotel = self.hotels[hotel_id]

        if name is not None:
            hotel["name"] = name
        if location is not None:
            hotel["location"] = location
        if rooms is not None:
            if not isinstance(rooms, int) or rooms < 0:
                print("Error: Rooms must be a non-negative integer.")
                return None
            if rooms < hotel["reserved_rooms"]:
                print("Error: Cannot set rooms less than reserved rooms.")
                return None
            hotel["rooms"] = rooms

        self._save_to_file()
        print(f"Hotel '{hotel_id}' updated successfully.")
        return hotel

    def reserve_room(self, hotel_id):
        """
        Reserve a room in the hotel.

        Args:
            hotel_id: ID of the hotel

        Returns:
            bool: True if reserved, False otherwise
        """
        if hotel_id not in self.hotels:
            print(f"Error: Hotel with ID '{hotel_id}' not found.")
            return False

        hotel = self.hotels[hotel_id]
        available = hotel["rooms"] - hotel["reserved_rooms"]

        if available <= 0:
            print(f"Error: No rooms available in hotel '{hotel_id}'.")
            return False

        hotel["reserved_rooms"] += 1
        self._save_to_file()
        print(f"Room reserved in hotel '{hotel['name']}'.")
        return True

    def cancel_reservation(self, hotel_id):
        """
        Cancel a room reservation in the hotel.

        Args:
            hotel_id: ID of the hotel

        Returns:
            bool: True if cancelled, False otherwise
        """
        if hotel_id not in self.hotels:
            print(f"Error: Hotel with ID '{hotel_id}' not found.")
            return False

        hotel = self.hotels[hotel_id]

        if hotel["reserved_rooms"] <= 0:
            print(f"Error: No reservations to cancel in hotel '{hotel_id}'.")
            return False

        hotel["reserved_rooms"] -= 1
        self._save_to_file()
        print(f"Reservation cancelled in hotel '{hotel['name']}'.")
        return True
