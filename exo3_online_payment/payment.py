from datetime import datetime

class Payment:
    def __init__(self, client, amount: float):
        self.client = client
        self.amount = amount
        self.date = datetime.now()
        self.is_cancelled = False

    def cancel(self):
        if not self.is_cancelled:
            self.is_cancelled = True
            return f"Payment of {self.amount}€ by {self.client.name} has been cancelled."
        else:
            return "This payment is already cancelled."

    def show_details(self):
        status = "Cancelled" if self.is_cancelled else "Confirmed"
        return f"Payment of {self.amount}€ - {self.date.strftime('%Y-%m-%d %H:%M:%S')} - {status}"
