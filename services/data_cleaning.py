
"""
Purpose:
Cleans and standardises incoming purchase data.

Prepares purchase information for validation and
database insertion without modifying historical records.
"""

from datetime import date, datetime
from decimal import Decimal, InvalidOperation


def clean_purchase_data(data):

    cleaned_data = data.copy()

    # 1. Clean text fields
    text_fields = [
        "Shipping Address State",
        "Title",
        "ASIN/ISBN (Product Code)",
        "Category",
        "Survey ResponseID"
    ]

    for field in text_fields:
        value = cleaned_data.get(field)

        if isinstance(value, str):
            value = value.strip()

            if field == "Survey ResponseID":
                cleaned_data[field] = value
            else:
                cleaned_data[field] = value if value else None

    # 2. Clean Order Date
    order_date = cleaned_data.get("Order Date")

    if isinstance(order_date, str):
        try:
            cleaned_data["Order Date"] = date.fromisoformat(
                order_date.strip()
            )
        except ValueError:
            pass

    elif isinstance(order_date, datetime):
        cleaned_data["Order Date"] = order_date.date()

    # 3. Clean numeric fields
    numeric_fields = [
        "Purchase Price Per Unit",
        "Purchase Value"
    ]

    for field in numeric_fields:
        value = cleaned_data.get(field)

        if value is not None:
            try:
                cleaned_data[field] = Decimal(str(value).strip())
            except (InvalidOperation, ValueError, TypeError):
                pass

    # 4. Clean Quantity
    quantity = cleaned_data.get("Quantity")

    if quantity is not None:
        try:
            numeric_quantity = Decimal(str(quantity).strip())

            if numeric_quantity.is_finite():
                if numeric_quantity == numeric_quantity.to_integral_value():
                    cleaned_data["Quantity"] = int(numeric_quantity)

        except (InvalidOperation, ValueError, TypeError):
            pass

    return cleaned_data
