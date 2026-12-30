# Financial calculations accurate ga cheyadaniki Decimal class ni import chesthunnam.
from decimal import Decimal

# Customer class ni vere file nunchi import chesthunnam.
# Order ki e customer order place chesaro store cheyadaniki idi use avuthundi.
from models.customer import Customer

# OrderItem class ni import chesthunnam.
# Order lo unna individual products details ni represent cheyadaniki use avuthundi.
from models.order_item import OrderItem


# Order ane class ni create chesthunnam.
# Customer place chesina complete order details ni ee class represent chesthundi.
class Order:

    # Constructor: Order object create chesinappudu automatic ga execute avuthundi.
    def __init__(
        self,
        order_id: int,                       # Order yokka unique ID ni receive chesthundi.
        customer: Customer,                  # Order place chesina Customer object ni receive chesthundi.
        items: list[OrderItem],              # Order lo unna OrderItem objects list ni receive chesthundi.
        discount_percentage: Decimal         # Customer ki apply chese discount percentage ni receive chesthundi.
    ):

        # Received order ID ni current Order object lo store chesthunnam.
        self.order_id: int = order_id

        # Customer object ni current Order object tho associate chesthunnam.
        self.customer: Customer = customer

        # OrderItem objects list ni current Order object lo store chesthunnam.
        self.items: list[OrderItem] = items

        # Discount percentage ni current Order object lo store chesthunnam.
        self.discount_percentage: Decimal = discount_percentage

    # Order lo unna anni products totals add chesi subtotal calculate chesthundi.
    # Return value Decimal type lo untundani specify chesthunnam.
    def calculate_subtotal(self) -> Decimal:

        # Subtotal calculation ni zero nunchi start chesthunnam.
        # Decimal("0") use cheyadam valla financial calculation Decimal format lone untundi.
        subtotal: Decimal = Decimal("0")

        # self.items list lo unna prathi OrderItem object ni one by one access chesthunnam.
        for item in self.items:

            # Current product total ni subtotal ki add chesthunnam.
            # item.calculate_total() ante price * quantity.
            subtotal += item.calculate_total()

        # Anni products totals add ayyaka final subtotal ni return chesthunnam.
        return subtotal

    # Order ki apply ayye discount amount ni calculate chesthundi.
    def calculate_discount(self) -> Decimal:

        # Subtotal * Discount Percentage / 100 formula use chesi discount amount calculate chesthunnam.
        return (
            self.calculate_subtotal()
            * self.discount_percentage
            / Decimal("100")
        )

    # Discount subtract chesina tarvatha customer pay cheyyalsina final amount calculate chesthundi.
    def calculate_final_total(self) -> Decimal:

        # Subtotal nunchi discount amount subtract chesi final total return chesthunnam.
        return self.calculate_subtotal() - self.calculate_discount()

    # Complete invoice details ni console lo display cheyadaniki method.
    # -> None ante ee method specific value ni return cheyyadu; output print chesthundi.
    def display(self) -> None:

        # Invoice ki top border print chesthunnam.
        print("\n==========================================")

        # Invoice heading print chesthunnam.
        print("                  INVOICE")

        # Invoice heading kinda border print chesthunnam.
        print("==========================================")

        # Order ID ni invoice lo display chesthunnam.
        print(f"Order ID    : {self.order_id}")

        # Order place chesina customer name ni display chesthunnam.
        print(f"Customer    : {self.customer.name}")

        # Customer yokka unique ID ni display chesthunnam.
        print(f"Customer ID : {self.customer.customer_id}")

        # Customer details ki products table ki madhya separator print chesthunnam.
        print("------------------------------------------")

        # Products table lo column headings ni aligned format lo display chesthunnam.
        print(
            f"{'Product':<15}"   # Product heading ni left side align chesi 15 spaces width isthunnam.
            f"{'Price':>10}"     # Price heading ni right side align chesi 10 spaces width isthunnam.
            f"{'Qty':>8}"        # Quantity heading ni right side align chesi 8 spaces width isthunnam.
            f"{'Total':>12}"     # Total heading ni right side align chesi 12 spaces width isthunnam.
        )

        # Column headings kinda separator print chesthunnam.
        print("------------------------------------------")

        # Order lo unna prathi product ni loop dwara access chesthunnam.
        for item in self.items:

            # Current product details ni invoice table lo display chesthunnam.
            print(
                f"{item.product_name:<15}"          # Product name ni left align chesi 15 spaces width isthunnam.
                f"{item.price:>10.2f}"              # Product price ni right align chesi 2 decimal places tho display chesthunnam.
                f"{item.quantity:>8}"               # Product quantity ni right align chesi display chesthunnam.
                f"{item.calculate_total():>12.2f}"  # Product total ni calculate chesi 2 decimal places tho display chesthunnam.
            )

        # Products table kinda separator print chesthunnam.
        print("------------------------------------------")

        # Anni products totals add chesina subtotal ni rupee symbol tho display chesthunnam.
        print(f"Subtotal        : ₹{self.calculate_subtotal():.2f}")

        # Apply chesina discount percentage ni display chesthunnam.
        print(f"Discount        : {self.discount_percentage}%")

        # Actual discount amount entha vachindo calculate chesi display chesthunnam.
        print(f"Discount Amount : ₹{self.calculate_discount():.2f}")

        # Discount details ki final amount ki madhya separator print chesthunnam.
        print("------------------------------------------")

        # Discount subtract chesina tarvatha customer pay cheyyalsina final amount display chesthunnam.
        print(f"Final Amount    : ₹{self.calculate_final_total():.2f}")

        # Invoice ki bottom border print chesthunnam.
        print("==========================================")