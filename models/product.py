# Decimal class ni import chesthunnam.
# Product prices financial values kabatti accurate calculations kosam Decimal use chesthunnam.
from decimal import Decimal

# Product ane class ni create chesthunnam.
# Application lo oka product ki sambandhinchina details ni ee class represent chesthundi.
class Product:

    # Constructor: Product object create chesinappudu automatic ga execute avuthundi.
    def __init__(
        self,
        product_id: int,    # Product yokka unique ID ni receive chesthundi.
        name: str,          # Product name ni receive chesthundi.
        price: Decimal      # Product price ni Decimal format lo receive chesthundi.
    ):

        # Constructor ki vachina product ID ni current object lo store chesthunnam.
        self.product_id: int = product_id

        # Constructor ki vachina product name ni current object lo store chesthunnam.
        self.name: str = name

        # Constructor ki vachina product price ni current object lo store chesthunnam.
        self.price: Decimal = price

    # Product details ni console lo display cheyadaniki method create chesthunnam.
    # -> None ante ee method value ni return cheyyadu; just print chesthundi.
    def display(self) -> None:

        # Product ID, name, price ni single formatted line lo display chesthunnam.
        print(
            f"Product ID: {self.product_id} | "  # Current product yokka ID ni print chesthunnam.
            f"Name: {self.name} | "               # Current product yokka name ni print chesthunnam.
            f"Price: ₹{self.price:.2f}"           # Price ni rupee symbol tho 2 decimal places lo print chesthunnam.
        )