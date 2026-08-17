"""
Search Bar Component
"""
import flet as ft
from src.utils.colors import BORDER_LIGHT, PRIMARY_OLIVE, TEXT_PRIMARY, TEXT_SECONDARY, WHITE_SURFACE

def SearchBar(
    value: str = "",
    on_change: callable = None,
    on_submit: callable = None,
    placeholder: str = "Buscar telas..."
) -> ft.Container:
    field = ft.TextField(
        value=value,
        placeholder_text=placeholder,
        prefix_icon=ft.Icons.SEARCH,
        border_color=BORDER_LIGHT,
        border_radius=12,
        content_padding=ft.Padding.symmetric(horizontal=16, vertical=12),
        text_size=14,
        text_style=ft.TextStyle(font_family="Poppins", color=TEXT_PRIMARY),
        cursor_color=PRIMARY_OLIVE,
        focused_border_color=PRIMARY_OLIVE,
        bgcolor=WHITE_SURFACE,
        on_change=lambda e: on_change(e.control.value) if on_change else None,
        on_submit=lambda e: on_submit(e.control.value) if on_submit else None,
        expand=True
    )

    return ft.Container(
        content=field,
        margin=ft.Margin.symmetric(vertical=4)
    )
