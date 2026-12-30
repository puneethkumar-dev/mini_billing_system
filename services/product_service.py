# Financial values accurate ga handle cheyadaniki Decimal class ni import chesthunnam.
from decimal import Decimal

# Product class ni models folder nunchi import chesthunnam.
# Product objects create / return cheyadaniki use avuthundi.
from models.product import Product

# PostgresStorage class ni import chesthunnam.
# Products data ni PostgreSQL database lo save & retrieve cheyadaniki use avuthundi.
from storage.postgres_storage import PostgresStorage


# ProductService ane class ni create chesthunnam.
# Product-related business operations anni ee class handle chesthundi.
class ProductService:

    # Constructor: ProductService object create chesinappudu automatic ga execute avuthundi.
    def __init__(self, storage: PostgresStorage):

        # Main application nunchi vachina PostgresStorage object ni
        # current ProductService object lo store chesthunnam.
        self.storage: PostgresStorage = storage

    # New product add cheyadaniki method create chesthunnam.
    # Product name and price ni parameters ga receive chesthundi.
    # Successfully database lo save chesina Product object ni return chesthundi.
    def add_product(
        self,
        name: str,       # Product name ni receive chesthundi.
        price: Decimal   # Product price ni Decimal format lo receive chesthundi.
    ) -> Product:

        # Product name empty ga undho ledho check chesthunnam.
        if not name:

            # Product name empty ga unte error raise chesthunnam.
            raise ValueError("Product name is required.")

        # Price finite value ah kadha and zero kanna ekkuva undha ani validate chesthunnam.
        if not price.is_finite() or price <= Decimal("0"):

            # Invalid price unte error raise chesthunnam.
            raise ValueError("Price must be greater than zero.")

        # PostgresStorage dwara product ni database lo save chesi,
        # generated product_id tho vachina Product object ni return chesthunnam.
        return self.storage.add_product(name, price)

    # Database lo unna products andarini retrieve cheyadaniki method.
    # Return type list[Product], ante Product objects unna list return chesthundi.
    def get_all_products(self) -> list[Product]:

        # PostgresStorage nunchi all products list retrieve chesi return chesthunnam.
        return self.storage.get_all_products()

    # Database lo minimum oka product aina undha leda ani check chese helper method.
    def has_products(self) -> bool:

        # PostgresStorage helper method call chesthunnam.
        return self.storage.has_products()
