class Admin:
    def __init__(self, name: str):
        self.name = name

    def view_payments(self, payments_list: list):
        if not payments_list:
            return "No payments found."
        result = "--- List of Payments ---\n"
        for p in payments_list:
            result += p.show_details() + "\n"
        return result.strip()

    def approve_cancellation(self, payment):
        if not payment.is_cancelled:
            message = payment.cancel()
            return f"{self.name} approved the cancellation.\n{message}"
        else:
            return "This payment has already been cancelled."
