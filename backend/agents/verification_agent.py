import json
import os

class VerificationAgent:
    def __init__(self):
        self.crm_path = os.path.join("backend", "data", "crm_server.json")

    def verify_customer(self, identifier: str):
        """Check CRM for existing customer by ID, phone, or email."""
        with open(self.crm_path, "r") as f:
            customers = json.load(f)

        identifier = identifier.strip().lower()

        for cust in customers:
            if (
                cust.get("customer_id", "").lower() == identifier
                or cust.get("phone", "").lower() == identifier
                or cust.get("email", "").lower() == identifier
            ):
                return cust

        return None

    def update_customer(self, customer_id, field, value):
        """Update CRM entry with new data."""
        with open(self.crm_path, "r") as f:
            customers = json.load(f)

        for cust in customers:
            if cust["customer_id"] == customer_id:
                cust[field] = value

        with open(self.crm_path, "w") as f:
            json.dump(customers, f, indent=4)
