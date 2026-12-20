
"""
Purpose:
Validates new purchase data before database insertion.

Checks:
1. Order date is valid.
2. Unit price is greater than zero.
3. Quantity is a positive integer.
4. Survey ResponseID is not empty.
5. Purchase Value matches unit price multiplied by quantity.

This module does not insert or modify database records.
"""

from datetime import datetime, date
from decimal import Decimal, InvalidOperation


def validate_purchase_data(data):

    errors = []

    # 1. Validate Order Date
    order_date = data.get("Order Date")

    if isinstance(order_date, datetime):
        order_date = order_date.date()

    elif isinstance(order_date, str):
        try:
            order_date = date.fromisoformat(order_date)
        except ValueError:
            errors.append("Order Date must be in YYYY-MM-DD format.")

    elif not isinstance(order_date, date):
        errors.append("Order Date is required and must be a valid date.")

    # 2. Validate Purchase Price Per Unit
    try:
        unit_price = Decimal(str(data.get("Purchase Price Per Unit")))
        if not unit_price.is_finite() or unit_price <= 0:
            errors.append("Unit price must be greater than zero.")
    except (InvalidOperation, ValueError, TypeError):
        unit_price = None
        errors.append("Unit price must be a valid number.")

    # 3. Validate Quantity
    quantity = data.get("Quantity")

    if isinstance(quantity, bool):
        errors.append("Quantity must be a positive integer.")
    else:
        try:
            numeric_quantity = Decimal(str(quantity))

            if (
                not numeric_quantity.is_finite()
                or numeric_quantity <= 0
                or numeric_quantity != numeric_quantity.to_integral_value()
            ):
                errors.append("Quantity must be a positive integer.")
            else:
                quantity = int(numeric_quantity)

        except (InvalidOperation, ValueError, TypeError):
            errors.append("Quantity must be a positive integer.")

    # 4. Validate Survey ResponseID
    response_id = data.get("Survey ResponseID")

    if response_id is None or not str(response_id).strip():
        errors.append("Survey ResponseID cannot be empty.")

    # 5. Calculate Purchase Value
    purchase_value = None

    if unit_price is not None and unit_price.is_finite() and unit_price > 0:
        if isinstance(quantity, int) and quantity > 0:
            purchase_value = (unit_price * quantity).quantize(
                Decimal("0.01")
            )

    # Check supplied Purchase Value, if provided
    supplied_value = data.get("Purchase Value")

    if supplied_value is not None and purchase_value is not None:
        try:
            supplied_value = Decimal(str(supplied_value))

            if (
                not supplied_value.is_finite()
                or supplied_value != purchase_value
            ):
                errors.append(
                    "Purchase Value does not match unit price multiplied by quantity."
                )

        except (InvalidOperation, ValueError, TypeError):
            errors.append("Purchase Value must be a valid number.")

    # Return validation result
    if errors:
        return {
            "is_valid": False,
            "errors": errors,
            "data": None
        }

    validated_data = data.copy()

    validated_data["Order Date"] = order_date
    validated_data["Purchase Price Per Unit"] = unit_price
    validated_data["Quantity"] = quantity
    validated_data["Survey ResponseID"] = str(response_id).strip()
    validated_data["Purchase Value"] = purchase_value

    return {
        "is_valid": True,
        "errors": [],
        "data": validated_data
    }
