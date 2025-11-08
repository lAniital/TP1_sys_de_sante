from payment import Payment

class Client:
    def __init__(self, name: str, email: str, password: str):
        self.name = name
        self.email = email
        self.__password = password
        self.is_logged_in = False
        self.payments = []

    def authenticate(self, email: str, password: str):
        if email == self.email and password == self.__password:
            self.is_logged_in = True
            return f"{self.name} logged in successfully."
        else:
            return "Invalid email or password."

    def make_payment(self, amount: float):
        if not self.is_logged_in:
            return "Error: please log in before making a payment."
        payment = Payment(self, amount)
        self.payments.append(payment)
        confirmation = self.receive_confirmation(payment)
        return f"Payment of {amount}€ completed successfully.\n{confirmation}"

    def receive_confirmation(self, payment):
        return f"Confirmation: Payment of {payment.amount}€ received for {self.name}."

    def request_cancellation(self, payment):
        return f"{self.name} requested cancellation for the payment of {payment.amount}€."
