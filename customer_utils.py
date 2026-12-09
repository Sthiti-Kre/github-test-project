
"""Simple customer utility functions for testing."""

def format_customer_name(first_name: str, last_name: str) -> str:
    """Return a properly formatted customer name."""
    return f"{first_name.strip().title()} {last_name.strip().title()}"


def get_customer_status(is_active: bool) -> str:
    """Return the customer's account status."""
    return "Active" if is_active else "Inactive"


def calculate_loyalty_points(purchase_count: int) -> int:
    """Calculate basic loyalty points."""
    if purchase_count < 0:
        raise ValueError("Purchase count cannot be negative")

    return purchase_count * 10


def get_customer_summary(
    first_name: str,
    last_name: str,
    is_active: bool,
    purchase_count: int
) -> dict:
    """Generate a basic customer summary."""
    return {
        "customer_name": format_customer_name(first_name, last_name),
        "status": get_customer_status(is_active),
        "loyalty_points": calculate_loyalty_points(purchase_count)
    }
