# Business Purpose: Find a product before adding it to an order.
# Error Explained: LookupError means the requested product is not available in the catalogue.
# Example Input: products = {"P10": "Notebook"}; product_id = "P99"
from http import HTTPStatus

def find_product(products, product_id):
    if product_id not in products:
        raise LookupError("Product was not found.")
    return products[product_id]

products = {"P10": "Notebook"}
product_id = "P99"

try:
    result = find_product(products, product_id)

except LookupError as error:
    print(f"Error: {type(error).__name__} - LookupError means the requested product is not available in the catalogue.")
    print("HTTP response:", HTTPStatus.NOT_FOUND.value)
    result = find_product(products, "P10")
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: LookupError - LookupError means the requested product is not available in the catalogue.
# HTTP response: 404
# Corrected result: Notebook
# Backend operation completed.
