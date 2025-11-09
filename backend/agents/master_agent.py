import json
import os
from backend.agents.verification_agent import VerificationAgent
from backend.agents.underwriting_agent import UnderwritingAgent
from backend.agents.sales_agent import SalesAgent
from backend.agents.sanction_agent import SanctionAgent


class MasterAgent:
    def __init__(self, gemini_api_key):
        self.gemini_api_key = gemini_api_key
        self.verification_agent = VerificationAgent()
        self.underwriting_agent = UnderwritingAgent()
        self.sales_agent = SalesAgent()
        self.sanction_agent = SanctionAgent()

    # ===============================
    # 💬 Chat Interaction Handler
    # ===============================
    def handle_message(self, user_input: str):
        user_input = user_input.lower()

        # Step 1: Initial loan inquiry
        if "loan" in user_input or "eligible" in user_input:
            return "Sure! Please share your registered phone number or email ID for verification."

        # Step 2: Identify customer
        if "@" in user_input or user_input.isdigit():
            customer = self.verification_agent.verify_customer(user_input)
            if not customer:
                return "No record found. Let's create a new profile. Please share your name, PAN, and monthly income."
            else:
                credit_data = self.underwriting_agent.check_credit(customer["customer_id"])
                offer = self.underwriting_agent.create_offer(customer, credit_data)
                return self.sales_agent.present_offer(offer)

        # Step 3: Negotiation or salary slip upload
        if "upload" in user_input or "salary" in user_input:
            return "Please upload your salary slip below, and I'll verify your updated eligibility."

        # Step 4: Final sanction approval
        if "approve" in user_input or "proceed" in user_input:
            pdf_path = self.sanction_agent.generate_sanction_letter()
            return f"🎉 Loan approved! Download your sanction letter here: {pdf_path}"

        return "I'm your Tata Capital Loan Assistant. Ask me about loan eligibility, offers, or approval steps."

    # ===============================
    # 📄 Salary Slip Upload Handler
    # ===============================
    def handle_salary_upload(self, customer_id: str, file_path: str):
        """
        Process uploaded salary slip:
        1️⃣ Parse (mock) salary from file name or assume increase.
        2️⃣ Re-run underwriting to check updated eligibility.
        3️⃣ If conditions met, generate sanction letter.
        """
        try:
            # Step 1: Load customer from CRM
            customer = self.verification_agent.verify_customer(customer_id)
            print("DEBUG: Searching for customer_id:", customer_id)
            print("DEBUG: CRM file lookup result:", customer)

            if not customer:
                return "⚠️ Could not find customer record for uploaded file."

            # Step 2: Simulate extracting salary info (mock parser)
            # Example: file named 'salary_95000.pdf' → monthly_income = 95000
            extracted_salary = self._mock_extract_salary(file_path)
            if extracted_salary:
                customer["monthly_income"] = extracted_salary

            # Step 3: Re-run underwriting logic
            credit_score = self.underwriting_agent.check_credit(customer["customer_id"])
            new_offer = self.underwriting_agent.create_offer(customer, credit_score)

            # Step 4: Apply EMI rule (<= 50% of income)
            monthly_emi = round(new_offer["preapproved_limit"] / new_offer["tenure"] * 0.036, 2)
            if monthly_emi <= 0.5 * customer["monthly_income"]:
                pdf_path = self.sanction_agent.generate_sanction_letter(new_offer)
                return (
                    f"✅ Salary verified! Based on your updated income, "
                    f"your loan is approved.\n\n📄 Download Sanction Letter: {pdf_path}"
                )
            else:
                return (
                    "⚠️ After reviewing your salary slip, the EMI exceeds 50% of your income. "
                    "Loan cannot be approved for the requested amount."
                )

        except Exception as e:
            return f"❌ Error processing salary slip: {str(e)}"

    # ===============================
    # 🧮 Helper: Mock salary extractor
    # ===============================
    def _mock_extract_salary(self, file_path: str):
        """
        Simple mock parser that reads numbers from filename.
        Example: salary_90000.pdf → returns 90000
        """
        try:
            filename = os.path.basename(file_path)
            digits = "".join([ch for ch in filename if ch.isdigit()])
            return int(digits) if digits else None
        except:
            return None
