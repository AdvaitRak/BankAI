import json
import os

class CRMService:
    def __init__(self):
        self.path = os.path.join("backend", "data", "crm_server.json")

    def get_customer(self, identifier):
        with open(self.path, "r") as f:
            customers = json.load(f)
        for cust in customers:
            if cust["phone"] == identifier or cust["email"].lower() == identifier.lower():
                return cust
        return None

    def add_customer(self, new_entry):
        with open(self.path, "r") as f:
            customers = json.load(f)
        customers.append(new_entry)
        with open(self.path, "w") as f:
            json.dump(customers, f, indent=4)
