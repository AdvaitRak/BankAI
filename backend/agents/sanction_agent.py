import os
from fpdf import FPDF
from datetime import datetime

class SanctionAgent:
    def __init__(self):
        self.output_dir = os.path.join("backend", "data", "sanction_letters")
        os.makedirs(self.output_dir, exist_ok=True)

    def generate_sanction_letter(self, offer=None):
        """Generate a simple sanction letter PDF."""
        if not offer:
            offer = {
                "customer_id": "UNKNOWN",
                "preapproved_limit": 500000,
                "interest_rate": 11.5,
                "tenure": 36
            }

        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)

        # Title
        pdf.cell(200, 10, txt="TATA CAPITAL - Personal Loan Sanction Letter", ln=True, align="C")
        pdf.ln(10)

        # Body text
        sanction_text = (
            f"Date: {datetime.now().strftime('%d-%m-%Y')}\n\n"
            f"Dear {offer.get('customer_name', 'Customer')},\n\n"
            f"We are pleased to inform you that your personal loan has been approved.\n\n"
            f"Sanction Details:\n"
            f"Loan Amount: Rs. {offer['preapproved_limit']:,}\n"
            f"Interest Rate: {offer['interest_rate']}%\n"
            f"Tenure: {offer['tenure']} months\n\n"
            f"Thank you for choosing Tata Capital.\n\n"
            f"Regards,\n"
            f"Tata Capital Loan Team"
        )

        pdf.multi_cell(0, 10, txt=sanction_text)

        # Save PDF file
        file_path = os.path.join(
            self.output_dir, f"{offer['customer_id']}_sanction_letter.pdf"
        )
        pdf.output(file_path)

        return file_path
