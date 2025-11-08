from client import Client
from admin import Admin

if __name__ == "__main__":
    # Create a client and an admin
    client1 = Client("Alice", "alice@example.com", "1234")
    admin = Admin("Bob")

    # Authentication
    print(client1.authenticate("alice@example.com", "1234"))

    # Payments
    print(client1.make_payment(150.0))
    print(client1.make_payment(75.0))

    # View all payments
    print(admin.view_payments(client1.payments))

    # Cancel a payment
    print(client1.request_cancellation(client1.payments[0]))
    print(admin.approve_cancellation(client1.payments[0]))

    # View payments after cancellation
    print(admin.view_payments(client1.payments))
