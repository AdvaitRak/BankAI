import json
import os
import random

class CreditBureauService:
    def __init__(self):
        self.path = os.path.join("backend", "data", "credit_bureau_api.json")

    def get_credit_score(self, customer_id):
        with open(self.path, "r") as f:
            records = json.load(f)
        for r in records:
            if r["customer_id"] == customer_id:
                return r["credit_score"]
        # Assign a random score if not found (for new customers)
        return random.randint(680, 800)
