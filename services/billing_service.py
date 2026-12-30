# Financial calculations kosam Decimal class ni import chesthunnam.
from decimal import Decimal

# Order class ni import chesthunnam.
# Complete order details ni represent cheyadaniki use avuthundi.
from models.order import Order

# OrderItem class ni import chesthunnam.
# Order lo individual product details ni represent cheyadaniki use avuthundi.
from models.order_item import OrderItem

# PostgresStorage class ni import chesthunnam.
# Customers, products, orders data ni PostgreSQL database lo access cheyadaniki use avuthundi.
from storage.postgres_storage import PostgresStorage


# BillingService ane class ni create chesthunnam.
# Billing and order creation ki sambandhinchina business logic ikkada maintain chestham.
class BillingService:

    # Constructor: BillingService object create chesinappudu automatic ga execute avuthundi.
    def __init__(self, storage: PostgresStorage):

        # Main application nunchi vachina PostgresStorage object ni
        # current BillingService object lo store chesthunnam.
        self.storage: PostgresStorage = storage

    # Customer order create cheyadaniki method.
    # Customer ID, product IDs with quantities, discount percentage receive chesthundi.
    # Successfully database lo save chesina Order object ni return chesthundi.
    def create_order(
        self,
        customer_id: int,                            # Order place chesthunna customer yokka ID.
        product_quantities: list[tuple[int, int]],   # Product ID and quantity pairs unna list.
        discount_percentage: Decimal                 # Apply cheyyalsina discount percentage.
    ) -> Order:

        # Database nunchi customer ID use chesi customer object ni retrieve chesthunnam.
        # Customer dorikithe object vasthundi; dorakakapothe None vasthundi.
        customer = self.storage.get_customer_by_id(customer_id)

        # Customer object dorakakapothe order create cheyyakudadhu.
        if customer is None:

            # ValueError raise chesi customer not found ani indicate chesthunnam.
            raise ValueError("Customer not found.")

        # Customer order lo minimum oka product aina undali.
        # Product list empty ga unte order create cheyyakudadhu.
        if not product_quantities:

            # Empty order ni prevent cheyadaniki error raise chesthunnam.
            raise ValueError("Order must contain at least one product.")

        # Discount finite ga undho, 0 kanna takkuva ledho,
        # 100 kanna ekkuva ledho validate chesthunnam.
        if (
            not discount_percentage.is_finite()
            or discount_percentage < Decimal("0")
            or discount_percentage > Decimal("100")
        ):

            # Invalid discount percentage unte error raise chesthunnam.
            raise ValueError("Discount must be between 0 and 100.")

        # OrderItem objects ni store cheyadaniki empty list create chesthunnam.
        # Ee list lo customer order chesina products anni add avuthayi.
        items: list[OrderItem] = []

        # product_quantities list lo unna prathi product ID and quantity pair ni access chesthunnam.
        # Example: (2001, 2) ante Product ID 2001 ki quantity 2.
        for product_id, quantity in product_quantities:

            # Database nunchi product ID use chesi product object retrieve chesthunnam.
            # Product dorakakapothe None vasthundi.
            product = self.storage.get_product_by_id(product_id)

            # Product object dorakakapothe order lo add cheyyalem.
            if product is None:

                # Product ID mention chesthu error raise chesthunnam.
                raise ValueError(
                    f"Product ID {product_id} not found."
                )

            # Quantity zero or negative ga undakudadhu.
            if quantity <= 0:

                # Invalid quantity unte error raise chesthunnam.
                raise ValueError("Quantity must be greater than zero.")

            # Valid product details and quantity use chesi OrderItem object create chesthunnam.
            item: OrderItem = OrderItem(
                product.product_id,   # Existing Product object nunchi product ID teesukuntunnam.
                product.name,         # Existing Product object nunchi product name teesukuntunnam.
                product.price,        # Existing Product object nunchi product price teesukuntunnam.
                quantity              # Customer select chesina quantity pass chesthunnam.
            )

            # Create chesina OrderItem object ni items list lo add chesthunnam.
            items.append(item)

        # Validated customer, items list, discount ni PostgreSQL database lo save chesthunnam.
        # Generated order_id tho return ayina Order object ni calling method ki return chesthunnam.
        return self.storage.add_order(
            customer,
            items,
            discount_percentage
        )

    # Database lo unna anni orders ni retrieve cheyadaniki method.
    # Return type list[Order], ante Order objects unna list return chesthundi.
    def get_all_orders(self) -> list[Order]:

        # PostgresStorage nunchi all orders list retrieve chesi return chesthunnam.
        return self.storage.get_all_orders()

    # Particular order ID use chesi specific order retrieve cheyadaniki method.
    # Requested order dorikithe Order object return chesthundi.
    def get_order(self, order_id: int) -> Order:

        # Database nunchi given order ID use chesi Order object retrieve chesthunnam.
        # Order dorakakapothe None vasthundi.
        order = self.storage.get_order_by_id(order_id)

        # Requested order database lo lekapothe error raise chesthunnam.
        if order is None:

            # Bill not found ani error message isthunnam.
            raise ValueError("Bill not found.")

        # Order dorikithe aa Order object ni return chesthunnam.
        return order
