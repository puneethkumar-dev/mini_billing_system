# Decimal class ni import chesthunnam.
# Product price calculations accurate ga undataniki Decimal use chestham.
from decimal import Decimal


# OrderItem ane class ni create chesthunnam.
# Oka order lo unna single product details ni ee class represent chesthundi.
class OrderItem:

    # Constructor: OrderItem object create chesinappudu automatic ga execute avuthundi.
    def __init__(
        self,
        product_id: int,       # Product yokka unique ID ni receive chesthundi.
        product_name: str,     # Product name ni receive chesthundi.
        price: Decimal,        # Product price ni Decimal format lo receive chesthundi.
        quantity: int          # Customer enni quantities order chesaro receive chesthundi.
    ):

        # Constructor ki vachina product_id ni current object lo store chesthunnam.
        self.product_id: int = product_id

        # Constructor ki vachina product_name ni current object lo store chesthunnam.
        self.product_name: str = product_name

        # Product price ni current object lo store chesthunnam.
        self.price: Decimal = price

        # Customer order chesina quantity ni current object lo store chesthunnam.
        self.quantity: int = quantity

    # Product total price calculate cheyadaniki method create chesthunnam.
    # Return value Decimal type lo untundani -> Decimal specify chesthunnam.
    def calculate_total(self) -> Decimal:

        # Single product price ni quantity tho multiply chesi total return chesthunnam.
        return self.price * self.quantity