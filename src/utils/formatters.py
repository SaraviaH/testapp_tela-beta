"""
Formatting helpers for Tela Boutique
"""
from datetime import datetime

def format_price(amount: float) -> str:
    """Format float price to Peruvian Soles (e.g., S/ 18.00)"""
    return f"S/ {amount:.2f}"

def format_price_per_meter(amount: float) -> str:
    """Format price per meter (e.g., S/ 18.00 / m)"""
    return f"S/ {amount:.2f} / m"

def format_meters(meters: int) -> str:
    """Format meters quantity (e.g. 2 m)"""
    return f"{meters} m"

def format_date(dt: datetime = None) -> str:
    """Format date to human readable Spanish string (e.g., 16 mayo 2026)"""
    if dt is None:
        dt = datetime.now()
    months = [
        "enero", "febrero", "marzo", "abril", "mayo", "junio",
        "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"
    ]
    return f"{dt.day} {months[dt.month - 1]} {dt.year}"
