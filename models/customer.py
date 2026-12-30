
# Customer information ni represent cheyadaniki Customer ane class create chesthunnam.
class Customer:

    # Constructor: Customer object create chesinappudu automatic ga execute avuthundhi.
    def __init__(
        self,
        customer_id: int,  # Customer ID integer value ga undali ani type hint isthunnam.
        name: str,         # Customer name string format lo undali.
        email: str,        # Customer email string format lo undali.
        phone: str         # Phone number ni string ga store chesthunnam.
    ):

        # self ante current object; customer_id parameter value ni object ki assign chesthunnam.
        self.customer_id: int = customer_id

        # Customer name ni current object lo store chesthunnam.
        self.name: str = name

        # Customer email ni current object lo store chesthunnam.
        self.email: str = email

        # Customer phone number ni current object lo store chesthunnam.
        self.phone: str = phone

    # Customer details display cheyadaniki display ane method create chesthunnam.
    # -> None ante ee method nunchi specific value ni return cheyyamu.
    def display(self) -> None:

        # Current customer object lo unna customer ID ni print chesthunnam.
        print(f"Customer ID : {self.customer_id}")

        # Current customer object lo unna name ni print chesthunnam.
        print(f"Name        : {self.name}")

        # Current customer object lo unna email ni print chesthunnam.
        print(f"Email       : {self.email}")

        # Current customer object lo unna phone number ni print chesthunnam.
        print(f"Phone       : {self.phone}")