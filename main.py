# PostgreSQL database errors ni clean ga handle cheyyadaniki psycopg import chesthunnam.
import psycopg

# PostgresStorage class ni storage package nunchi import chesthunnam.
from storage.postgres_storage import PostgresStorage

# Customer, Product and Billing related business operations handle chese services import chesthunnam.
from services.customer_service import CustomerService
from services.product_service import ProductService
from services.billing_service import BillingService

# User input ni different formats lo validate cheyyadaniki helper functions import chesthunnam.
from utils.input_helper import (
    read_name,                # Customer name validate cheyyadaniki.
    read_email,               # Email format validate cheyyadaniki.
    read_phone,               # Phone number validate cheyyadaniki.
    read_string,              # General non-empty string input kosam.
    read_int,                 # Integer input kosam.
    read_positive_int,        # Positive integer input kosam.
    read_positive_decimal,    # Positive decimal input kosam.
    read_discount             # Discount percentage validate cheyyadaniki.
)


# Mana complete billing application ni represent chese class.
class BillingApplication:

    # Object create chesinappudu automatically execute ayye constructor.
    def __init__(self):

        # Oka PostgresStorage object create chesthunnam.
        # Ee object PostgreSQL database tho connection & SQL operations handle chesthundi.
        self.storage: PostgresStorage = PostgresStorage()

        # Application start avvagane database tables lekapothe automatic ga create chesthunnam.
        self.storage.initialize_database()

        # CustomerService object create chesi same storage object pass chesthunnam.
        self.customer_service: CustomerService = CustomerService(
            self.storage
        )

        # ProductService object create chesi same storage object pass chesthunnam.
        self.product_service: ProductService = ProductService(
            self.storage
        )

        # BillingService object create chesi same storage object pass chesthunnam.
        self.billing_service: BillingService = BillingService(
            self.storage
        )

    # ----------------------------------
    # CUSTOMER MANAGEMENT
    # ----------------------------------

    # New customer create cheyyadaniki use chese method.
    def create_customer(self) -> None:

        # Customer creation section heading display chesthunnam.
        print("\n--- CREATE CUSTOMER ---")

        # User nunchi valid customer name teesukuntunnam.
        name = read_name("Enter customer name: ")

        # User nunchi valid email address teesukuntunnam.
        email = read_email("Enter customer email: ")

        # User nunchi valid 10-digit phone number teesukuntunnam.
        phone = read_phone("Enter customer phone: ")

        # Customer creation lo possible ga raise ayye ValueError / DB errors ni handle chesthunnam.
        try:

            # CustomerService method call chesi customer create chesthunnam.
            customer = self.customer_service.create_customer(
                name, email, phone
            )

            # Customer successfully create ayithe generated ID display chesthunnam.
            print(
                f"Customer created successfully! "
                f"ID: {customer.customer_id}"
            )

        # Service nunchi ValueError (empty fields / duplicate email or phone) vasthe handle chesthunnam.
        except ValueError as error:

            # Error message user ki display chesthunnam.
            print(error)

        # Database level errors vasthe app crash avvakunda display chesthunnam.
        except psycopg.Error as error:

            print(f"Database error while creating customer: {error}")

    # Existing customers andarini display cheyyadaniki use chese method.
    def view_customers(self) -> None:

        # Customer list heading display chesthunnam.
        print("\n--- CUSTOMER LIST ---")

        try:
            # CustomerService nunchi all customers list retrieve chesthunnam.
            customers = self.customer_service.get_all_customers()
        except psycopg.Error as error:
            print(f"Database error while fetching customers: {error}")
            return

        # Customers list empty ayithe ee condition True avuthundhi.
        if not customers:

            # Customers available lerani user ki chepthunnam.
            print("No customers found.")

            # Ee method execution ikkade stop chesthunnam.
            return

        # Customers list lo unna prathi customer object ni access chesthunnam.
        for customer in customers:

            # Customer object lo unna display method call chesthunnam.
            customer.display()

            # Customers madhya separator print chesthunnam.
            print("--------------------------------")

    # ----------------------------------
    # PRODUCT MANAGEMENT
    # ----------------------------------

    # New product add cheyyadaniki use chese method.
    def add_product(self) -> None:

        # Product creation heading display chesthunnam.
        print("\n--- ADD PRODUCT ---")

        # User nunchi non-empty product name teesukuntunnam.
        name: str = read_string("Enter product name: ")

        # User nunchi zero kanna ekkuva unna product price teesukuntunnam.
        price = read_positive_decimal("Enter product price: ")

        # Product creation lo possible errors ni handle cheyyadaniki try block.
        try:

            # ProductService method call chesi product create chesthunnam.
            product = self.product_service.add_product(
                name, price
            )

            # Product successfully add ayithe generated product ID display chesthunnam.
            print(
                f"Product added successfully! "
                f"ID: {product.product_id}"
            )

        # ProductService ValueError raise chesthe handle chesthunnam.
        except ValueError as error:

            # Error message display chesthunnam.
            print(error)

        # Database level errors vasthe app crash avvakunda display chesthunnam.
        except psycopg.Error as error:

            print(f"Database error while adding product: {error}")

    # Existing products anni display cheyyadaniki use chese method.
    def view_products(self) -> None:

        # Product list heading display chesthunnam.
        print("\n--- PRODUCT LIST ---")

        try:
            # ProductService nunchi all products retrieve chesthunnam.
            products = self.product_service.get_all_products()
        except psycopg.Error as error:
            print(f"Database error while fetching products: {error}")
            return

        # Products list empty ayithe ee condition execute avuthundhi.
        if not products:

            # Products available levani user ki chepthunnam.
            print("No products found.")

            # Method execution stop chesthunnam.
            return

        # Products list lo unna prathi product object ni access chesthunnam.
        for product in products:

            # Product object lo unna display method call chesthunnam.
            product.display()

    # ----------------------------------
    # BILLING MANAGEMENT
    # ----------------------------------

    # Customer order create chesi bill generate cheyyadaniki use chese method.
    def create_bill(self) -> None:

        # Bill creation heading display chesthunnam.
        print("\n--- CREATE BILL ---")

        try:
            # Database lo minimum oka customer aina unnara ledho check chesthunnam.
            if not self.customer_service.has_customers():

                # Customers lekunda bill create cheyyalem ani user ki chepthunnam.
                print("Please create a customer first.")

                # Bill creation method execution stop chesthunnam.
                return

            # Database lo minimum oka product aina undha ledho check chesthunnam.
            if not self.product_service.has_products():

                # Products lekunda bill create cheyyalem ani user ki chepthunnam.
                print("Please add products first.")

                # Bill creation method execution stop chesthunnam.
                return
        except psycopg.Error as error:
            print(f"Database error while checking data: {error}")
            return

        # Available customers andarini user ki display chesthunnam.
        self.view_customers()

        # User nunchi customer ID integer ga teesukuntunnam.
        customer_id: int = read_int("\nEnter customer ID: ")

        # Available products anni user ki display chesthunnam.
        self.view_products()

        # Selected product ID and quantity pairs store cheyyadaniki empty list create chesthunnam.
        product_quantities: list[tuple[int, int]] = []

        # User multiple products select cheyyadaniki loop start chesthunnam.
        while True:

            # User nunchi product ID teesukuntunnam.
            # 0 enter chesthe product selection complete avuthundhi.
            product_id: int = read_int(
                "\nEnter product ID (0 to finish): "
            )

            # Product ID 0 ayithe selection loop nunchi exit avuthunnam.
            if product_id == 0:
                break

            # Selected product quantity ni positive integer ga teesukuntunnam.
            quantity = read_positive_int("Enter quantity: ")

            # Product ID and quantity ni tuple ga create chesi list lo add chesthunnam.
            product_quantities.append((product_id, quantity))

        # User okka product kuda select cheyyakapothe ee condition True avuthundhi.
        if not product_quantities:

            # Products select cheyyaledani bill cancel ayindani display chesthunnam.
            print("No products selected. Bill cancelled.")

            # Bill creation method execution stop chesthunnam.
            return

        # User nunchi valid 0-100 madhya discount percentage teesukuntunnam.
        discount_percentage = read_discount(
            "Enter discount percentage (0-100): "
        )

        # Order creation and bill generation lo possible errors ni handle chesthunnam.
        try:

            # BillingService call chesi order create cheyyadaniki required details pass chesthunnam.
            order = self.billing_service.create_order(
                customer_id,
                product_quantities,
                discount_percentage
            )

            # Order successfully create ayithe confirmation message display chesthunnam.
            print("\nBill created successfully!")

            # Created order object lo unna display method call chesi complete invoice print chesthunnam.
            order.display()

        # Invalid customer ID, product ID or discount lanti errors ni handle chesthunnam.
        except ValueError as error:

            # Error message user ki display chesthunnam.
            print(error)

        # Database level errors vasthe app crash avvakunda display chesthunnam.
        except psycopg.Error as error:

            print(f"Database error while creating bill: {error}")

    # Existing bills anni short summary format lo display cheyyadaniki method.
    def view_all_bills(self) -> None:

        # All bills heading display chesthunnam.
        print("\n--- ALL BILLS ---")

        try:
            # BillingService nunchi all orders retrieve chesthunnam.
            orders = self.billing_service.get_all_orders()
        except psycopg.Error as error:
            print(f"Database error while fetching bills: {error}")
            return

        # Orders list empty ayithe ee condition execute avuthundhi.
        if not orders:

            # Bills available levani user ki chepthunnam.
            print("No bills found.")

            # Method execution stop chesthunnam.
            return

        # Orders list lo unna prathi order object ni access chesthunnam.
        for order in orders:

            # Prathi order ID, customer name and final amount summary display chesthunnam.
            print(
                f"Order ID: {order.order_id} | "
                f"Customer: {order.customer.name} | "
                f"Total: ₹{order.calculate_final_total():.2f}"
            )

    # Particular bill complete details display cheyyadaniki use chese method.
    def view_bill_details(self) -> None:

        # Bill details heading display chesthunnam.
        print("\n--- VIEW BILL DETAILS ---")

        # User nunchi order ID integer ga teesukuntunnam.
        order_id: int = read_int("Enter order ID: ")

        # Order retrieval lo possible errors ni handle chesthunnam.
        try:

            # BillingService nunchi requested order object retrieve chesthunnam.
            order = self.billing_service.get_order(order_id)

            # Retrieved order complete invoice details display chesthunnam.
            order.display()

        # Requested order ID available lekapothe ValueError handle chesthunnam.
        except ValueError as error:

            # Error message user ki display chesthunnam.
            print(error)

        # Database level errors vasthe app crash avvakunda display chesthunnam.
        except psycopg.Error as error:

            print(f"Database error while fetching bill details: {error}")

    # ----------------------------------
    # APPLICATION MENU
    # ----------------------------------

    # Application main menu ni continuously display chesi user choices process chese method.
    def run(self) -> None:

        # User Exit option select chese varaku menu repeat avuthundhi.
        while True:

            # Menu top border display chesthunnam.
            print("\n====================================")

            # Application title display chesthunnam.
            print("       CUSTOMER BILLING SYSTEM")

            # Menu bottom border display chesthunnam.
            print("====================================")

            # Customer management options display chesthunnam.
            print("\nCUSTOMER MANAGEMENT")
            print("1. Create Customer")
            print("2. View Customers")

            # Product management options display chesthunnam.
            print("\nPRODUCT MANAGEMENT")
            print("3. Add Product")
            print("4. View Products")

            # Billing management options display chesthunnam.
            print("\nBILLING MANAGEMENT")
            print("5. Create Bill")
            print("6. View All Bills")
            print("7. View Bill Details")

            # Application exit option display chesthunnam.
            print("\n8. Exit")

            # User enter chesina menu choice ni string ga teesukoni extra spaces remove chesthunnam.
            choice: str = input("\nEnter your choice: ").strip()

            # User 1 select chesthe create_customer method call avuthundhi.
            if choice == "1":
                self.create_customer()

            # User 2 select chesthe view_customers method call avuthundhi.
            elif choice == "2":
                self.view_customers()

            # User 3 select chesthe add_product method call avuthundhi.
            elif choice == "3":
                self.add_product()

            # User 4 select chesthe view_products method call avuthundhi.
            elif choice == "4":
                self.view_products()

            # User 5 select chesthe create_bill method call avuthundhi.
            elif choice == "5":
                self.create_bill()

            # User 6 select chesthe view_all_bills method call avuthundhi.
            elif choice == "6":
                self.view_all_bills()

            # User 7 select chesthe view_bill_details method call avuthundhi.
            elif choice == "7":
                self.view_bill_details()

            # User 8 select chesthe application nunchi exit avuthunnam.
            elif choice == "8":

                # Thank you message display chesthunnam.
                print("Thank you for using Billing System!")

                # while loop ni terminate chesthunnam.
                break

            # User 1-8 kakunda vere choice enter chesthe ee block execute avuthundhi.
            else:

                # Invalid menu choice ani user ki message display chesthunnam.
                print("Invalid choice. Please try again.")


# Ee file direct ga execute chesinappudu matrame kindha code run avuthundhi.
if __name__ == "__main__":

    try:
        # BillingApplication class ki object create chesthunnam.
        application: BillingApplication = BillingApplication()

        # Application main menu start cheyyadaniki run method call chesthunnam.
        application.run()

    # PostgreSQL start avvakapothe or .env password/database details wrong unte friendly message chupisthunnam.
    except psycopg.OperationalError as error:
        print("\nCould not connect to PostgreSQL database!")
        print(f"Error details: {error}")
        print(
            "Please check that PostgreSQL is running, the database exists, "
            "and your '.env' file has the correct DB_HOST, DB_PORT, DB_NAME, "
            "DB_USER, and DB_PASSWORD."
        )

    # Vere database startup errors (example: permission error) handle chesthunnam.
    except psycopg.Error as error:
        print("\nDatabase setup error!")
        print(f"Error details: {error}")
