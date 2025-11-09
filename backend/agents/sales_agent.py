class SalesAgent:
    def __init__(self):
        pass

    def present_offer(self, offer):
        """Return a friendly chat message presenting the offer."""
        amt = f"₹{offer['preapproved_limit']:,}"
        rate = offer["interest_rate"]
        tenure = offer["tenure"]

        return (
            f"✅ Based on your profile and credit score ({offer['credit_score']}), "
            f"you’re eligible for up to {amt} at {rate}% interest for {tenure} months.\n\n"
            f"Would you like to proceed or request a higher amount?"
        )

    def handle_negotiation(self, requested_amount, offer):
        """Handle negotiation logic for higher loan request."""
        preapproved = offer["preapproved_limit"]

        if requested_amount <= preapproved:
            return "Your requested amount is within the pre-approved limit. Ready to proceed!"
        elif requested_amount <= 2 * preapproved:
            return "That’s above your pre-approved limit. Please upload your latest salary slip for verification."
        else:
            return "Sorry, your request exceeds the maximum eligible limit for your current profile."
