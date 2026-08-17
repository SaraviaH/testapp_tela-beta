"""
Empty State Placeholder Component
"""
import flet as ft
from src.utils.colors import TEXT_PRIMARY, TEXT_SECONDARY, PRIMARY_OLIVE
from src.utils.styles import heading_medium, secondary_text

def EmptyState(
    icon: str = ft.Icons.SHOPPING_BAG_OUTLINED,
    title: str = "No hay productos",
    subtitle: str = "Tu lista está vacía en este momento.",
    action_button: ft.Control = None
) -> ft.Container:
    controls = [
        ft.Icon(icon, size=64, color=PRIMARY_OLIVE),
        heading_medium(title),
        secondary_text(subtitle),
    ]
    if action_button:
        controls.append(ft.Container(height=12))
        controls.append(action_button)

    return ft.Container(
        content=ft.Column(
            controls=controls,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8
        ),
        alignment=ft.Alignment.CENTER,
        padding=ft.Padding.all(32)
    )
