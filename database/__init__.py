# modules/utils.py

def format_currency(amount: int | float) -> str:
    """Formats large financial integers into clean readable text ($B / $M)."""
    if amount >= 1_000_000_000:
        return f"${amount / 1_000_000_000:.2f} Billion"
    elif amount >= 1_000_000:
        return f"${amount / 1_000_000:.2f} Million"
    return f"${amount:,.2f}"