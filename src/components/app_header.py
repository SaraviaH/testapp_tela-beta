"""
App Header Component
"""
import flet as ft
from src.utils.colors import PRIMARY_OLIVE, TEXT_PRIMARY, WHITE_SURFACE, ACCENT_TERRACOTTA, BORDER_LIGHT
from src.utils.styles import heading_medium

def AppHeader(
    title: str = "Inicio",
    show_cart: bool = True,
    cart_count: int = 0,
    on_cart_click: callable = None,
    on_back_click: callable = None,
    actions: list = None
) -> ft.Container:
    left_controls = []
    if on_back_click:
        left_controls.append(
            ft.IconButton(
                icon=ft.Icons.ARROW_BACK,
                icon_color=TEXT_PRIMARY,
                icon_size=22,
                on_click=lambda e: on_back_click()
            )
        )
    left_controls.append(heading_medium(title))

    right_controls = actions or []

    if show_cart and on_cart_click:
        cart_icon = ft.IconButton(
            icon=ft.Icons.SHOPPING_BAG_OUTLINED,
            icon_color=PRIMARY_OLIVE,
            icon_size=24,
            on_click=lambda e: on_cart_click()
        )
        if cart_count > 0:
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
                top=2,
                right=2
            )
            cart_widget = ft.Stack(controls=[cart_icon, badge])
        else:
            cart_widget = cart_icon
            
        right_controls.append(cart_widget)

    return ft.Container(
        content=ft.Row(
            controls=[
                ft.Row(controls=left_controls, vertical_alignment=ft.CrossAxisAlignment.CENTER, spacing=8),
                ft.Row(controls=right_controls, vertical_alignment=ft.CrossAxisAlignment.CENTER, spacing=8)
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER
        ),
        bgcolor=WHITE_SURFACE,
        border=ft.Border.only(bottom=ft.BorderSide(1, BORDER_LIGHT)),
        padding=ft.Padding.symmetric(horizontal=16, vertical=10),
        height=60
    )
