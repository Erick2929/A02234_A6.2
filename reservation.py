"""
Reservation management module for the reservation system.
Provides operations to create and cancel reservations with JSON persistence.
"""
import json
import os
import uuid

from hotel import Hotel
from customer import Customer


class Reservation:
    """Class to manage reservation operations with file persistence."""

    DATA_FILE = "data/reservations.json"

    def __init__(self):
        """Initialize Reservation manager and load existing data."""
        self.reservations = {}
        self.hotel_manager = Hotel()
        self.customer_manager = Customer()
        self._load_from_file()

    def _load_from_file(self):
        """Load reservations data from JSON file."""
        if os.path.exists(self.DATA_FILE):
            try:
                with open(self.DATA_FILE, 'r', encoding='utf-8') as file:
                    self.reservations = json.load(file)
            except json.JSONDecodeError as e:
                print(f"Error: Invalid JSON in {self.DATA_FILE}: {e}")
                self.reservations = {}
            except IOError as e:
                print(f"Error reading file {self.DATA_FILE}: {e}")
                self.reservations = {}

    def _save_to_file(self):
        """Save reservations data to JSON file."""
        os.makedirs(os.path.dirname(self.DATA_FILE), exist_ok=True)
        try:
            with open(self.DATA_FILE, 'w', encoding='utf-8') as file:
                json.dump(self.reservations, file, indent=2)
        except IOError as e:
            print(f"Error writing file {self.DATA_FILE}: {e}")

    def create_reservation(self, customer_id, hotel_id):
        """
        Create a new reservation.

        Args:
            customer_id: ID of the customer making the reservation
            hotel_id: ID of the hotel to reserve

        Returns:
            dict: Created reservation data or None if failed
        """
        # Validate customer exists
        if customer_id not in self.customer_manager.customers:
            print(f"Error: Customer with ID '{customer_id}' not found.")
            return None

        # Validate hotel exists
        if hotel_id not in self.hotel_manager.hotels:
            print(f"Error: Hotel with ID '{hotel_id}' not found.")
            return None

        # Try to reserve a room
        if not self.hotel_manager.reserve_room(hotel_id):
            return None

        reservation_id = str(uuid.uuid4())[:8]
        reservation = {
            "reservation_id": reservation_id,
            "customer_id": customer_id,
            "hotel_id": hotel_id
        }
        self.reservations[reservation_id] = reservation
        self._save_to_file()
        print(f"Reservation '{reservation_id}' created successfully.")
        return reservation

    def cancel_reservation(self, reservation_id):
        """
        Cancel a reservation.

        Args:
            reservation_id: ID of the reservation to cancel

        Returns:
            bool: True if cancelled, False otherwise
        """
        if reservation_id not in self.reservations:
            print(f"Error: Reservation with ID '{reservation_id}' not found.")
            return False

        reservation = self.reservations[reservation_id]
        hotel_id = reservation["hotel_id"]

        # Release the room in the hotel
        self.hotel_manager.cancel_reservation(hotel_id)

        del self.reservations[reservation_id]
        self._save_to_file()
        print(f"Reservation '{reservation_id}' cancelled successfully.")
        return True
