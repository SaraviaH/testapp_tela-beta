"""
Status Badge Pill Component
"""
import flet as ft
from src.utils.colors import (
    STATUS_LIGHT_GREEN, STATUS_GREEN_TEXT,
    STATUS_BLUE_BG, STATUS_BLUE_TEXT,
    STATUS_ORANGE_BG, STATUS_ORANGE_TEXT,
    ACCENT_TERRACOTTA, WHITE_SURFACE
)
from src.utils.styles import RADIUS_ROUND

def StatusBadge(status: str) -> ft.Container:
    if status == "Confirmado":
        bg = STATUS_LIGHT_GREEN
        fg = STATUS_GREEN_TEXT
    elif status == "Enviado":
        bg = STATUS_BLUE_BG
        fg = STATUS_BLUE_TEXT
    elif status == "Entregado":
        bg = "#E2F0D9"
        fg = "#2D6A4F"
    elif status == "Cancelado":
        bg = "#FADBD8"
        fg = ACCENT_TERRACOTTA
    else:
        bg = STATUS_ORANGE_BG
        fg = STATUS_ORANGE_TEXT

    return ft.Container(
        content=ft.Text(
            value=status,
            size=12,
            weight=ft.FontWeight.W_600,
            color=fg,
            font_family="Poppins"
        ),
        bgcolor=bg,
        border_radius=RADIUS_ROUND,
        padding=ft.Padding.symmetric(horizontal=12, vertical=4)
    )
