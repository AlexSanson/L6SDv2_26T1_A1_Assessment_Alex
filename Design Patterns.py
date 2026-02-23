"""Design Patterns."""
# Payment methods (Factory Pattern)
class PaymentMethod:
    def process_payment(self, amount):
        pass

class CreditCardPayment(PaymentMethod):
    def process_payment(self, amount):
        return f"Processed ${amount:.2f} using Credit Card."

class PayPalPayment(PaymentMethod):
    def process_payment(self, amount):
        return f"Processed ${amount:.2f} using PayPal."

class BankTransferPayment(PaymentMethod):
    def process_payment(self, amount):
        return f"Processed ${amount:.2f} using Bank Transfer."

class PaymentFactory:
    def create_payment(self, payment_type):
        if payment_type == "Credit Card":
            return CreditCardPayment()
        elif payment_type == "PayPal":
            return PayPalPayment()
        elif payment_type == "Bank Transfer":
            return BankTransferPayment()
        else:
            raise ValueError("Unknown payment type")

print("----- Task 3.1 -----")
# Display output
payment_factory = PaymentFactory()
payments = [
    payment_factory.create_payment("Credit Card"),
    payment_factory.create_payment("PayPal"),
    payment_factory.create_payment("Bank Transfer")
]
for payment in payments:
    print(payment.process_payment(223.45))

print("\n" + payment_factory.create_payment("Credit Card").process_payment(20))


print()

# Database connection (Singleton Pattern)
class DatabaseManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseManager, cls).__new__(cls)
            cls._instance.connections = []
        return cls._instance

    def connect(self, device_name):
        self.connections.append(f"Connected {device_name} to database.")

    def get_connections(self):
        return self.connections

print("--- Task 3.2 ---")
database = DatabaseManager()

database.connect("Order Module")
database.connect("Payment Module")
database.connect("Inventory Module")

for connection in database.get_connections():
    print(connection)