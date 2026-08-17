"""
Quantity Selector (+ / - meters) Component
"""
import flet as ft
from src.utils.colors import BORDER_LIGHT, PRIMARY_OLIVE, TEXT_PRIMARY, WHITE_SURFACE
from src.utils.styles import RADIUS_SM

def QuantitySelector(
    value: int,
    on_change: callable,
    min_value: int = 1,
    max_value: int = 99
) -> ft.Row:
    def decrease(e):
        if value > min_value:
            on_change(value - 1)

    def increase(e):
        if value < max_value:
            on_change(value + 1)

    btn_minus = ft.Container(
        content=ft.Icon(ft.Icons.REMOVE, size=16, color=TEXT_PRIMARY),
        width=32,
        height=32,
        bgcolor="#F0EEE9",
        border_radius=RADIUS_SM,
        alignment=ft.Alignment.CENTER,
        on_click=decrease,
        ink=True
    )

    btn_plus = ft.Container(
        content=ft.Icon(ft.Icons.ADD, size=16, color=TEXT_PRIMARY),
        width=32,
        height=32,
        bgcolor="#F0EEE9",
        border_radius=RADIUS_SM,
        alignment=ft.Alignment.CENTER,
        on_click=increase,
        ink=True
    )

    text_val = ft.Text(
        value=str(value),
        size=15,
        weight=ft.FontWeight.BOLD,
        color=TEXT_PRIMARY,
        font_family="Poppins",
        alignment=ft.Alignment.CENTER
    )

    return ft.Row(
        controls=[btn_minus, text_val, btn_plus],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=12
    )
