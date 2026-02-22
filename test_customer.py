"""Unit tests for the Customer class."""
# pylint: disable=protected-access,invalid-name
import unittest
import os
from customer import Customer


class TestCustomer(unittest.TestCase):
    """Test cases for Customer class."""

    def setUp(self):
        """Set up test fixtures."""
        self.customer = Customer()
        self.customer.DATA_FILE = "data/test_customers.json"
        self.customer.customers = {}

    def tearDown(self):
        """Clean up test files."""
        if os.path.exists("data/test_customers.json"):
            os.remove("data/test_customers.json")

    # Positive test cases
    def test_create_customer_successfully(self):
        """Test creating a customer with valid data."""
        result = self.customer.create_customer(
            "C001", "John Doe", "john@email.com"
        )
        self.assertIsNotNone(result)
        self.assertEqual(result["name"], "John Doe")
        self.assertEqual(result["email"], "john@email.com")

    def test_delete_customer_successfully(self):
        """Test deleting an existing customer."""
        self.customer.create_customer("C001", "John Doe", "john@email.com")
        result = self.customer.delete_customer("C001")
        self.assertTrue(result)
        self.assertNotIn("C001", self.customer.customers)

    def test_display_customer_info(self):
        """Test displaying customer information."""
        self.customer.create_customer("C001", "John Doe", "john@email.com")
        result = self.customer.display_customer_info("C001")
        self.assertIsNotNone(result)
        self.assertEqual(result["customer_id"], "C001")

    def test_modify_customer_info(self):
        """Test modifying customer information."""
        self.customer.create_customer("C001", "John Doe", "john@email.com")
        result = self.customer.modify_customer_info("C001", name="Jane Doe")
        self.assertIsNotNone(result)
        self.assertEqual(result["name"], "Jane Doe")

    def test_modify_customer_email(self):
        """Test modifying customer email."""
        self.customer.create_customer("C001", "John Doe", "john@email.com")
        result = self.customer.modify_customer_info(
            "C001", email="newemail@email.com"
        )
        self.assertIsNotNone(result)
        self.assertEqual(result["email"], "newemail@email.com")

    # Negative test cases
    def test_create_customer_duplicate_id(self):
        """Test creating a customer with duplicate ID fails."""
        self.customer.create_customer("C001", "John Doe", "john@email.com")
        result = self.customer.create_customer(
            "C001", "Jane Doe", "jane@email.com"
        )
        self.assertIsNone(result)

    def test_create_customer_invalid_email(self):
        """Test creating a customer with invalid email fails."""
        result = self.customer.create_customer("C001", "John Doe", "invalid")
        self.assertIsNone(result)

    def test_create_customer_invalid_email_no_domain(self):
        """Test creating a customer with email without domain fails."""
        result = self.customer.create_customer("C001", "John Doe", "john@")
        self.assertIsNone(result)

    def test_delete_nonexistent_customer(self):
        """Test deleting a non-existent customer fails."""
        result = self.customer.delete_customer("INVALID")
        self.assertFalse(result)

    def test_display_nonexistent_customer(self):
        """Test displaying a non-existent customer fails."""
        result = self.customer.display_customer_info("INVALID")
        self.assertIsNone(result)

    def test_modify_nonexistent_customer(self):
        """Test modifying a non-existent customer fails."""
        result = self.customer.modify_customer_info("INVALID", name="New")
        self.assertIsNone(result)

    def test_modify_customer_invalid_email(self):
        """Test modifying customer with invalid email fails."""
        self.customer.create_customer("C001", "John Doe", "john@email.com")
        result = self.customer.modify_customer_info("C001", email="invalid")
        self.assertIsNone(result)

    def test_load_invalid_json(self):
        """Test loading invalid JSON data handles error."""
        os.makedirs("data", exist_ok=True)
        with open("data/test_customers.json", 'w', encoding='utf-8') as f:
            f.write("invalid json data")
        customer = Customer()
        customer.DATA_FILE = "data/test_customers.json"
        customer._load_from_file()
        self.assertEqual(customer.customers, {})

    def test_valid_email_formats(self):
        """Test various valid email formats."""
        valid_emails = [
            "test@example.com",
            "user.name@domain.org",
            "user+tag@example.co.uk"
        ]
        for i, email in enumerate(valid_emails):
            result = self.customer.create_customer(f"C{i}", "Test", email)
            self.assertIsNotNone(result, f"Email {email} should be valid")


if __name__ == '__main__':
    unittest.main()
