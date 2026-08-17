"""
Mobile Bottom Navigation Bar Component
"""
import flet as ft
from src.utils.colors import PRIMARY_OLIVE, TEXT_SECONDARY, WHITE_SURFACE, BORDER_LIGHT, ACCENT_TERRACOTTA
from src.utils.styles import nav_text

def BottomNavigation(
    selected_index: int,
    on_change: callable,
    cart_count: int = 0
) -> ft.Container:
    items = [
        ("Inicio", ft.Icons.HOME_OUTLINED, ft.Icons.HOME),
        ("Catálogo", ft.Icons.GRID_VIEW_OUTLINED, ft.Icons.GRID_VIEW),
        ("Carrito", ft.Icons.SHOPPING_CART_OUTLINED, ft.Icons.SHOPPING_CART),
        ("Pedidos", ft.Icons.RECEIPT_LONG_OUTLINED, ft.Icons.RECEIPT_LONG),
        ("Perfil", ft.Icons.PERSON_OUTLINED, ft.Icons.PERSON),
    ]

    nav_controls = []
    for idx, (label, icon_outline, icon_solid) in enumerate(items):
        is_active = (idx == selected_index)
        color = PRIMARY_OLIVE if is_active else TEXT_SECONDARY
        icon_name = icon_solid if is_active else icon_outline

        icon_widget = ft.Icon(icon_name, color=color, size=22)

        # If Cart tab and has items, add badge
        if idx == 2 and cart_count > 0:
            badge = ft.Container(
                content=ft.Text(
                    str(cart_count),
                    size=10,
                    weight=ft.FontWeight.BOLD,
                    color=WHITE_SURFACE
                ),
                bgcolor=ACCENT_TERRACOTTA,
                border_radius=ft.BorderRadius.all(10),
                padding=ft.Padding.symmetric(horizontal=5, vertical=1),
                top=-4,
                right=-8
            )
            icon_container = ft.Stack(controls=[icon_widget, badge])
        else:
            icon_container = icon_widget

        nav_item = ft.Container(
            content=ft.Column(
                controls=[
                    icon_container,
                    nav_text(label, color=color)
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=2
            ),
            expand=True,
            on_click=lambda e, i=idx: on_change(i),
            ink=True,
            padding=ft.Padding.symmetric(vertical=6)
        )
        nav_controls.append(nav_item)

    return ft.Container(
        content=ft.Row(
            controls=nav_controls,
            alignment=ft.MainAxisAlignment.SPACE_AROUND,
            vertical_alignment=ft.CrossAxisAlignment.CENTER
        ),
        bgcolor=WHITE_SURFACE,
        border=ft.Border.only(top=ft.BorderSide(1, BORDER_LIGHT)),
        height=60,
        padding=ft.Padding.symmetric(horizontal=8)
    )
