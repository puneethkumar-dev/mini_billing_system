# Customer class ni models folder nunchi import chesthunnam.
# Customers dictionary lo Customer objects store cheyadaniki use avuthundi.
from models.customer import Customer

# Product class ni models folder nunchi import chesthunnam.
# Products dictionary lo Product objects store cheyadaniki use avuthundi.
from models.product import Product

# Order class ni models folder nunchi import chesthunnam.
# Orders dictionary lo Order objects store cheyadaniki use avuthundi.
from models.order import Order

# MemoryStorage ane class ni create chesthunnam.
# Application ki required ayye in-memory dictionaries and ID counters ni maintain chesthundi.
class MemoryStorage:

    # Constructor: MemoryStorage object create chesinappudu automatic ga execute avuthundi.
    def __init__(self):

        # Customers ni store cheyadaniki empty dictionary create chesthunnam.
        # int ante dictionary key Customer ID,
        # Customer ante dictionary value Customer object.
        self.customers: dict[int, Customer] = {}

        # Products ni store cheyadaniki empty dictionary create chesthunnam.
        # int ante dictionary key Product ID,
        # Product ante dictionary value Product object.
        self.products: dict[int, Product] = {}

        # Orders ni store cheyadaniki empty dictionary create chesthunnam.
        # int ante dictionary key Order ID,
        # Order ante dictionary value Order object.
        self.orders: dict[int, Order] = {}

        # First customer ki assign cheyyalsina initial ID ni 1001 ga set chesthunnam.
        self.next_customer_id: int = 1001

        # First product ki assign cheyyalsina initial ID ni 2001 ga set chesthunnam.
        self.next_product_id: int = 2001

        # First order ki assign cheyyalsina initial ID ni 5001 ga set chesthunnam.
        self.next_order_id: int = 5001