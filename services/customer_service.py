# Customer class ni models folder nunchi import chesthunnam.
# Customer objects create / return cheyadaniki ee class use avuthundi.
from models.customer import Customer

# PostgresStorage class ni storage folder nunchi import chesthunnam.
# Customers data ni PostgreSQL database lo save & retrieve cheyadaniki use avuthundi.
from storage.postgres_storage import PostgresStorage


# CustomerService ane class ni create chesthunnam.
# Customer creation and retrieval ki sambandhinchina business logic ikkada maintain chestham.
class CustomerService:

    # Constructor: CustomerService object create chesinappudu automatic ga execute avuthundi.
    def __init__(self, storage: PostgresStorage):

        # Main application nunchi vachina PostgresStorage object ni
        # current CustomerService object lo store chesthunnam.
        self.storage: PostgresStorage = storage

    # New customer create cheyadaniki method.
    # Customer name, email, phone ni parameters ga receive chesthundi.
    # Successfully database lo save chesina Customer object ni return chesthundi.
    def create_customer(
        self,
        name: str,       # Customer name ni receive chesthundi.
        email: str,      # Customer email ni receive chesthundi.
        phone: str       # Customer phone number ni receive chesthundi.
    ) -> Customer:

        # Name, email, phone lo edaina empty ga unte validation fail avuthundi.
        if not name or not email or not phone:

            # Required customer details missing unte error raise chesthunnam.
            raise ValueError("All customer fields are required.")

        # PostgresStorage dwara customer ni database lo save chesi,
        # generated customer_id tho return ayina Customer object ni return chesthunnam.
        return self.storage.add_customer(name, email, phone)

    # Database lo unna customers andarini retrieve cheyadaniki method.
    # Return type list[Customer], ante Customer objects unna list return chesthundi.
    def get_all_customers(self) -> list[Customer]:

        # PostgresStorage nunchi all customers list retrieve chesi return chesthunnam.
        return self.storage.get_all_customers()

    # Database lo minimum oka customer aina unnara leda ani check chese helper method.
    def has_customers(self) -> bool:

        # PostgresStorage helper method call chesthunnam.
        return self.storage.has_customers()
