from decimal import Decimal, InvalidOperation

try:
    Decimal("ten rupees")
except InvalidOperation:
    print("Error: InvalidOperation — amount is not numeric.")
amount = Decimal("10.50")
print("Fix:", amount)

