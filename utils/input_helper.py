
import re  # Regular Expressions use cheyyadaniki re module import chesthunnam.

from decimal import Decimal, InvalidOperation  # Money calculations ki Decimal, invalid decimal input handle cheyyadaniki InvalidOperation import chesthunnam.


def read_string(prompt: str) -> str:  # User nunchi non-empty string input teesukune function.

    while True:  # Valid input vacche varaku loop continue avuthundhi.

        value: str = input(prompt).strip()  # User input teesukoni, starting and ending spaces remove chesthunnam.

        if value:  # Input empty ga lekapothe condition True avuthundhi.
            return value  # Valid string ni function nunchi return chesthunnam.

        print("Input cannot be empty.")  # Empty input isthe error message display chesthunnam.


def read_name(prompt: str) -> str:  # Customer name valid format lo undho ledho check chese function.

    while True:  # Correct name enter chese varaku loop run avuthundhi.

        value: str = input(prompt).strip()  # User enter chesina name teesukoni extra spaces remove chesthunnam.

        if re.fullmatch(r"[A-Za-z]+(?:[ '-][A-Za-z]+)*", value):  # Name lo allowed characters unnayo regex tho check chesthunnam.
            return value  # Name valid ayithe return chesthunnam.

        print("Invalid name. Use only letters, spaces, hyphens or apostrophes.")  # Invalid name ayithe error message chupisthunnam.


def read_email(prompt: str) -> str:  # User enter chesina email basic format lo undho ledho check chese function.

    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"  # Valid email format ni represent chese regular expression.

    while True:  # Valid email enter chese varaku loop continue avuthundhi.

        value: str = input(prompt).strip()  # User email input teesukoni extra spaces remove chesthunnam.

        if re.fullmatch(pattern, value):  # Email pattern ki match avuthundho ledho check chesthunnam.
            return value  # Email valid ayithe return chesthunnam.

        print("Invalid email. Please enter a valid email address.")  # Email format wrong ayithe error message chupisthunnam.


def read_phone(prompt: str) -> str:  # Indian mobile number format validate chese function.

    while True:  # Valid phone number enter chese varaku loop run avuthundhi.

        value: str = input(prompt).strip()  # User enter chesina phone number teesukuntunnam.

        if re.fullmatch(r"[6-9][0-9]{9}", value):  # First digit 6-9 madhya undali, remaining 9 digits 0-9 madhya undali.
            return value  # Phone number valid ayithe return chesthunnam.

        print("Invalid phone number. Enter a valid 10-digit Indian mobile number.")  # Invalid phone number ayithe message display chesthunnam.


def read_int(prompt: str) -> int:  # User input ni integer ga convert chese function.

    while True:  # Valid integer enter chese varaku loop continue avuthundhi.

        try:  # Conversion successful avuthundho ledho check cheyyadaniki try block.

            value: int = int(input(prompt))  # User input ni int data type loki convert chesthunnam.

            return value  # Integer conversion successful ayithe return chesthunnam.

        except ValueError:  # User abc lanti invalid integer input isthe ee block execute avuthundhi.
            print("Please enter a valid integer.")  # Invalid integer ki error message display chesthunnam.


def read_positive_int(prompt: str) -> int:  # Zero kanna ekkuva unna integer input accept chese function.

    while True:  # Positive integer vacche varaku loop continue avuthundhi.

        value: int = read_int(prompt)  # Mundhu read_int function use chesi valid integer input teesukuntunnam.

        if value > 0:  # Integer zero kanna ekkuva undho ledho check chesthunnam.
            return value  # Positive integer ayithe return chesthunnam.

        print("Value must be greater than zero.")  # Zero or negative value ayithe error message chupisthunnam.


def read_decimal(prompt: str) -> Decimal:  # User input ni Decimal data type loki convert chese function.

    while True:  # Valid finite decimal number vacche varaku loop continue avuthundhi.

        try:  # Decimal conversion errors handle cheyyadaniki try block.

            value: Decimal = Decimal(input(prompt))  # User input ni Decimal object ga convert chesthunnam.

            if value.is_finite():  # Value NaN or Infinity kakunda normal finite number aa ani check chesthunnam.
                return value  # Finite decimal ayithe return chesthunnam.

            print("Please enter a finite number.")  # NaN or Infinity ayithe error message chupisthunnam.

        except InvalidOperation:  # Invalid decimal format enter chesthe ee exception execute avuthundhi.
            print("Please enter a valid decimal number.")  # Invalid decimal input ki error message chupisthunnam.


def read_positive_decimal(prompt: str) -> Decimal:  # Zero kanna ekkuva unna decimal value accept chese function.

    while True:  # Positive decimal value enter chese varaku loop run avuthundhi.

        value: Decimal = read_decimal(prompt)  # Mundhu valid finite decimal input teesukuntunnam.

        if value > Decimal("0"):  # Decimal value zero kanna ekkuva undho ledho check chesthunnam.
            return value  # Positive decimal ayithe return chesthunnam.

        print("Value must be greater than zero.")  # Zero or negative value ayithe error message chupisthunnam.


def read_discount(prompt: str) -> Decimal:  # Discount percentage 0 nunchi 100 madhya undho ledho validate chese function.

    while True:  # Valid discount percentage enter chese varaku loop continue avuthundhi.

        value: Decimal = read_decimal(prompt)  # User nunchi valid finite decimal input teesukuntunnam.

        if Decimal("0") <= value <= Decimal("100"):  # Discount 0 kanna takkuva kakunda 100 kanna ekkuva kakunda check chesthunnam.
            return value  # Valid discount percentage ayithe return chesthunnam.

        print("Discount must be between 0 and 100.")  # Invalid discount ayithe error message display chesthunnam.
