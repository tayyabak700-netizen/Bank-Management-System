import random
import string
import re


class Utils:
    @staticmethod
    def generate_account_number():
        """Generate a unique account number."""

        letters = random.choices(string.ascii_uppercase, k=2)
        digits = random.choices(string.digits, k=8)

        account_number = letters + digits
        random.shuffle(account_number)

        return "".join(account_number)

    @staticmethod
    def validate_email(email):
        """Validate email format."""

        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

        return re.match(pattern, email) is not None

    @staticmethod
    def validate_pin(pin):
        """PIN must contain exactly 4 digits."""

        return pin.isdigit() and len(pin) == 4