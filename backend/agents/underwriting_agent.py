import json
import os
import random

class UnderwritingAgent:
    def __init__(self):
        self.crm_path = os.path.join("backend", "data", "crm_server.json")
        self.credit_path = os.path.join("backend", "data", "credit_bureau_api.json")
        self.offer_mart_path = os.path.join("backend", "data", "offer_mart_server.json")

    def check_credit(self, customer_id):
        """Fetch credit score from Credit Bureau mock file"""
        with open(self.credit_path, "r") as f:
            scores = json.load(f)
        for record in scores:
            if record["customer_id"] == customer_id:
                return record["credit_score"]
        return random.randint(650, 800)

    def create_offer(self, customer, credit_score):
        """Generate a loan offer and write to Offer Mart"""
        income = customer["monthly_income"]
        active_loans = customer["current_loan_details"]["total_monthly_outflow"]

        # Loan limit logic
        if credit_score >= 750:
            preapproved = (income * 20) - active_loans
            rate = 11.5
        elif 700 <= credit_score < 750:
            preapproved = income * 15
            rate = 12.0
        else:
            preapproved = income * 10
            rate = 13.5

        offer = {
            "customer_id": customer["customer_id"],
            "credit_score": credit_score,
            "preapproved_limit": round(preapproved, 2),
            "interest_rate": rate,
            "tenure": 36
        }

        # Save dynamically to offer_mart_server.json
        self._write_offer(offer)
        return offer

    def _write_offer(self, offer):
        """Write or update offer in offer mart"""
        if not os.path.exists(self.offer_mart_path):
            data = []
        else:
            with open(self.offer_mart_path, "r") as f:
                try:
                    data = json.load(f)
                except json.JSONDecodeError:
                    data = []

        # Update existing or append new
        updated = False
        for i, record in enumerate(data):
            if record["customer_id"] == offer["customer_id"]:
                data[i] = offer
                updated = True
        if not updated:
            data.append(offer)

        with open(self.offer_mart_path, "w") as f:
            json.dump(data, f, indent=4)
