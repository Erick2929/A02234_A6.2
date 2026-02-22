"""
Customer management module for the reservation system.
Provides CRUD operations for customers with JSON persistence.
"""
import json
import os
import re


class Customer:
    """Class to manage customer operations with file persistence."""

    DATA_FILE = "data/customers.json"

    def __init__(self):
        """Initialize Customer manager and load existing data."""
        self.customers = {}
        self._load_from_file()

    def _load_from_file(self):
        """Load customers data from JSON file."""
        if os.path.exists(self.DATA_FILE):
            try:
                with open(self.DATA_FILE, 'r', encoding='utf-8') as file:
                    self.customers = json.load(file)
            except json.JSONDecodeError as e:
                print(f"Error: Invalid JSON in {self.DATA_FILE}: {e}")
                self.customers = {}
            except IOError as e:
                print(f"Error reading file {self.DATA_FILE}: {e}")
                self.customers = {}

    def _save_to_file(self):
        """Save customers data to JSON file."""
        os.makedirs(os.path.dirname(self.DATA_FILE), exist_ok=True)
        try:
            with open(self.DATA_FILE, 'w', encoding='utf-8') as file:
                json.dump(self.customers, file, indent=2)
        except IOError as e:
            print(f"Error writing file {self.DATA_FILE}: {e}")

    @staticmethod
    def _is_valid_email(email):
        """Validate email format."""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    def create_customer(self, customer_id, name, email):
        """
        Create a new customer.

        Args:
            customer_id: Unique identifier for the customer
            name: Customer name
            email: Customer email

        Returns:
            dict: Created customer data or None if failed
        """
        if customer_id in self.customers:
            print(f"Error: Customer with ID '{customer_id}' already exists.")
            return None

        if not self._is_valid_email(email):
            print(f"Error: Invalid email format '{email}'.")
            return None

        customer = {
            "customer_id": customer_id,
            "name": name,
            "email": email
        }
        self.customers[customer_id] = customer
        self._save_to_file()
        print(f"Customer '{name}' created successfully.")
        return customer

    def delete_customer(self, customer_id):
        """
        Delete a customer by ID.

        Args:
            customer_id: ID of the customer to delete

        Returns:
            bool: True if deleted, False otherwise
        """
        if customer_id not in self.customers:
            print(f"Error: Customer with ID '{customer_id}' not found.")
            return False

        del self.customers[customer_id]
        self._save_to_file()
        print(f"Customer '{customer_id}' deleted successfully.")
        return True

    def display_customer_info(self, customer_id):
        """
        Display customer information.

        Args:
            customer_id: ID of the customer to display

        Returns:
            dict: Customer data or None if not found
        """
        if customer_id not in self.customers:
            print(f"Error: Customer with ID '{customer_id}' not found.")
            return None

        customer = self.customers[customer_id]
        print(f"Customer ID: {customer['customer_id']}")
        print(f"Name: {customer['name']}")
        print(f"Email: {customer['email']}")
        return customer

    def modify_customer_info(self, customer_id, name=None, email=None):
        """
        Modify customer information.

        Args:
            customer_id: ID of the customer to modify
            name: New name (optional)
            email: New email (optional)

        Returns:
            dict: Updated customer data or None if failed
        """
        if customer_id not in self.customers:
            print(f"Error: Customer with ID '{customer_id}' not found.")
            return None

        customer = self.customers[customer_id]

        if name is not None:
            customer["name"] = name
        if email is not None:
            if not self._is_valid_email(email):
                print(f"Error: Invalid email format '{email}'.")
                return None
            customer["email"] = email

        self._save_to_file()
        print(f"Customer '{customer_id}' updated successfully.")
        return customer
