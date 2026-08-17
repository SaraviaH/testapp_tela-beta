"""
Typography, padding, border radius, and style helpers for Flet controls
"""
import flet as ft
from src.utils.colors import (
    PRIMARY_OLIVE, DARK_OLIVE, BEIGE, CREAM_BG, WHITE_SURFACE,
    TEXT_PRIMARY, TEXT_SECONDARY, BORDER_LIGHT
)

# Border Radii
RADIUS_SM = ft.BorderRadius.all(8)
RADIUS_MD = ft.BorderRadius.all(12)
RADIUS_LG = ft.BorderRadius.all(16)
RADIUS_ROUND = ft.BorderRadius.all(999)

# Shadows
SHADOW_SOFT = ft.BoxShadow(
    spread_radius=1,
    blur_radius=8,
    color=ft.Colors.with_opacity(0.06, "#000000"),
    offset=ft.Offset(0, 2)
)

SHADOW_MEDIUM = ft.BoxShadow(
    spread_radius=2,
    blur_radius=12,
    color=ft.Colors.with_opacity(0.10, "#000000"),
    offset=ft.Offset(0, 4)
)

def heading_large(text: str, color: str = TEXT_PRIMARY) -> ft.Text:
    """Títulos principales: 24-28 px, bold"""
    return ft.Text(
        value=text,
        size=24,
        weight=ft.FontWeight.BOLD,
        color=color,
        font_family="Poppins"
    )

def heading_medium(text: str, color: str = TEXT_PRIMARY) -> ft.Text:
    """Títulos de sección: 18-20 px, semibold"""
    return ft.Text(
        value=text,
        size=18,
        weight=ft.FontWeight.W_600,
        color=color,
        font_family="Poppins"
    )

def product_title(text: str, color: str = TEXT_PRIMARY) -> ft.Text:
    """Nombres de productos: 14-16 px, semibold"""
    return ft.Text(
        value=text,
        size=15,
        weight=ft.FontWeight.W_600,
        color=color,
        font_family="Poppins",
        max_lines=1,
        overflow=ft.TextOverflow.ELLIPSIS
    )

def body_text(text: str, color: str = TEXT_PRIMARY) -> ft.Text:
    """Texto normal: 14 px"""
    return ft.Text(
        value=text,
        size=14,
        weight=ft.FontWeight.NORMAL,
        color=color,
        font_family="Poppins"
    )

def secondary_text(text: str, color: str = TEXT_SECONDARY) -> ft.Text:
    """Texto secundario: 12-13 px"""
    return ft.Text(
        value=text,
        size=12,
        weight=ft.FontWeight.NORMAL,
        color=color,
        font_family="Poppins"
    )

def price_text(text: str, color: str = TEXT_PRIMARY) -> ft.Text:
    """Precios: 14-16 px, bold"""
    return ft.Text(
        value=text,
        size=15,
        weight=ft.FontWeight.BOLD,
        color=color,
        font_family="Poppins"
    )

def nav_text(text: str, color: str = TEXT_SECONDARY) -> ft.Text:
    """Textos de navegación: 11-12 px"""
    return ft.Text(
        value=text,
        size=11,
        weight=ft.FontWeight.W_500,
        color=color,
        font_family="Poppins"
    )
