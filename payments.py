"""Small payments helper used to test the PR risk workflow."""

import os


def get_api_key() -> str:
    """Read the payment provider key from the environment."""
    key = os.environ.get("PAYMENTS_API_KEY")
    if not key:
        raise RuntimeError("PAYMENTS_API_KEY is not set")
    return key


def calculate_total(amount: float, tax_rate: float = 0.18) -> float:
    """Amount plus tax, rounded to 2 decimals."""
    if amount < 0:
        raise ValueError("amount must not be negative")
    return round(amount * (1 + tax_rate), 2)


def create_charge(customer_id: str, amount: float, currency: str = "INR") -> dict:
    """Build a charge request for the provider."""
    return {
        "customer": customer_id,
        "amount": calculate_total(amount),
        "currency": currency,
        "api_key_set": bool(get_api_key()),
    }
