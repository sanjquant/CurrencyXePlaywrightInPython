"""Utility helpers for extracting and formatting XE rate values."""

from __future__ import annotations

import re
from typing import Iterable


NUMBER_PATTERN = re.compile(r"(\d+(?:\.\d+)?)")
RATE_PATTERN = re.compile(r"=\s*([0-9.]+)")



def extract_and_format_number(text: str) -> str | None:
    """Extract the first numeric value from text and format it to 2 decimals."""
    cleaned = text.replace(",", "")
    match = NUMBER_PATTERN.search(cleaned)
    if not match:
        return None
    return f"{float(match.group(1)):.2f}"



def multiply_first_rate_with_value(rates: Iterable[str], amount: float) -> str:
    """Use the first XE displayed rate to compute the expected converted amount."""
    rates = list(rates)
    if not rates:
        raise ValueError("rates array is empty or not provided")

    first_rate = rates[0]
    if not isinstance(first_rate, str):
        raise TypeError("The first element of rates is not a string")

    rate_match = RATE_PATTERN.search(first_rate)
    if not rate_match:
        raise ValueError("Failed to extract a numerical value from the rates array")

    rate_value = float(rate_match.group(1))
    if not isinstance(amount, (int, float)):
        raise TypeError("amount is not a valid number")

    return f"{rate_value * float(amount):.2f}"
