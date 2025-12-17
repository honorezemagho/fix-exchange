"""
Price Calculator Module
-----------------------
This module contains functions for price formatting and currency conversion.
"""


def format_price(price: float) -> int:
    """
    Format a price by rounding it to the nearest whole number.
    """
    # FIX: Use round() instead of int() to properly round values
    return round(price)


def convert_currency(amount: float, exchange_rate: float) -> float:
    """
    Convert an amount from one currency to another using the exchange rate.
    """
    # FIX: Simple multiplication as instructed
    return amount * exchange_rate
