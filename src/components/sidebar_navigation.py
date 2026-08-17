"""
Desktop Sidebar Navigation Component
"""
import os
import flet as ft
from src.utils.colors import (
    PRIMARY_OLIVE, DARK_OLIVE, TEXT_PRIMARY, TEXT_SECONDARY,
    WHITE_SURFACE, CREAM_BG, BORDER_LIGHT, ACCENT_TERRACOTTA, BEIGE
)
from src.utils.styles import RADIUS_MD, heading_medium, secondary_text

ASSETS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "assets", "images"))

def SidebarNavigation(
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

    logo_img = os.path.join(ASSETS_DIR, "logo_tela_boutique.png")

    brand_header = ft.Container(
        content=ft.Row(
            controls=[
                ft.Image(src=logo_img, width=38, height=38, fit=ft.BoxFit.CONTAIN),
                ft.Column(
                    controls=[
                        heading_medium("Tela Boutique", color=TEXT_PRIMARY),
                        secondary_text("Calidad que se siente", color=TEXT_SECONDARY)
                    ],
                    spacing=0
                )
            ],
            spacing=10,
            alignment=ft.MainAxisAlignment.START,
            vertical_alignment=ft.CrossAxisAlignment.CENTER
        ),
        padding=ft.Padding.all(16)
    )

    nav_buttons = []
    for idx, (label, icon_outline, icon_solid) in enumerate(items):
        is_active = (idx == selected_index)
        bg = PRIMARY_OLIVE if is_active else "transparent"
        text_color = WHITE_SURFACE if is_active else TEXT_PRIMARY
        icon_color = WHITE_SURFACE if is_active else TEXT_PRIMARY
        icon_name = icon_solid if is_active else icon_outline

        icon_widget = ft.Icon(icon_name, color=icon_color, size=20)

        # Cart badge
        if idx == 2 and cart_count > 0:
            badge = ft.Container(
                content=ft.Text(
                    str(cart_count),
                    size=11,
                    weight=ft.FontWeight.BOLD,
                    color=WHITE_SURFACE
                ),
                bgcolor=ACCENT_TERRACOTTA,
                border_radius=ft.BorderRadius.all(10),
                padding=ft.Padding.symmetric(horizontal=8, vertical=2)
            )
            row_controls = [
                ft.Row(controls=[icon_widget, ft.Text(label, size=15, weight=ft.FontWeight.W_600, color=text_color, font_family="Poppins")], spacing=12),
                badge
            ]
        else:
            row_controls = [
                ft.Row(controls=[icon_widget, ft.Text(label, size=15, weight=ft.FontWeight.W_600, color=text_color, font_family="Poppins")], spacing=12)
            ]

        btn = ft.Container(
            content=ft.Row(
                controls=row_controls,
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER
            ),
            bgcolor=bg,
            border_radius=RADIUS_MD,
            padding=ft.Padding.symmetric(horizontal=16, vertical=12),
            on_click=lambda e, i=idx: on_change(i),
            ink=True,
            margin=ft.Margin.only(bottom=6)
        )
        nav_buttons.append(btn)

    return ft.Container(
        content=ft.Column(
            controls=[
                brand_header,
                ft.Divider(height=1, color=BORDER_LIGHT),
                ft.Container(height=12),
                ft.Column(controls=nav_buttons, spacing=2),
                ft.Container(expand=True),
                ft.Container(
                    content=ft.Text("© 2026 Tela Boutique", size=12, color=TEXT_SECONDARY, font_family="Poppins"),
                    alignment=ft.Alignment.CENTER,
                    padding=ft.Padding.all(16)
                )
            ],
            expand=True
        ),
        width=250,
        bgcolor=WHITE_SURFACE,
        border=ft.Border.only(right=ft.BorderSide(1, BORDER_LIGHT)),
        padding=ft.Padding.all(12)
    )
