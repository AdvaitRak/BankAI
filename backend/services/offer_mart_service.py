import json
import os

class OfferMartService:
    def __init__(self):
        self.path = os.path.join("backend", "data", "offer_mart_server.json")

    def save_offer(self, offer):
        if not os.path.exists(self.path):
            data = []
        else:
            with open(self.path, "r") as f:
                try:
                    data = json.load(f)
                except json.JSONDecodeError:
                    data = []

        # Update if exists, else append
        for i, rec in enumerate(data):
            if rec["customer_id"] == offer["customer_id"]:
                data[i] = offer
                break
        else:
            data.append(offer)

        with open(self.path, "w") as f:
            json.dump(data, f, indent=4)

    def get_offer(self, customer_id):
        with open(self.path, "r") as f:
            data = json.load(f)
        for offer in data:
            if offer["customer_id"] == customer_id:
                return offer
        return None
