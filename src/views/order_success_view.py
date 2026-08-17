"""
Order Success View Component
"""
import flet as ft
from src.models.order import Order
from src.utils.colors import (
    PRIMARY_OLIVE, DARK_OLIVE, BEIGE, CREAM_BG, WHITE_SURFACE,
    TEXT_PRIMARY, TEXT_SECONDARY, BORDER_LIGHT, STATUS_LIGHT_GREEN
)
from src.utils.styles import heading_large, heading_medium, secondary_text, body_text, price_text, RADIUS_LG, SHADOW_SOFT
from src.utils.formatters import format_price
from src.components.primary_button import PrimaryButton
from src.components.secondary_button import SecondaryButton

def OrderSuccessView(
    order: Order,
    on_view_orders: callable,
    on_continue_shopping: callable
) -> ft.Control:
    check_icon = ft.Container(
        content=ft.Icon(ft.Icons.CHECK, size=48, color=PRIMARY_OLIVE),
        width=90,
        height=90,
        bgcolor=STATUS_LIGHT_GREEN,
        border_radius=ft.BorderRadius.all(999),
        alignment=ft.Alignment.CENTER
    )

    card_content = ft.Column(
        controls=[
            check_icon,
            ft.Container(height=8),
            heading_large("¡Pedido realizado!", color=TEXT_PRIMARY),
            secondary_text("Tu pedido ha sido recibido correctamente y se encuentra en procesamiento.", color=TEXT_SECONDARY),
            ft.Container(height=16),
            ft.Container(
                content=ft.Column(
                    controls=[
                        secondary_text("Número de pedido:"),
                        ft.Text(order.order_number, size=18, weight=ft.FontWeight.BOLD, color=PRIMARY_OLIVE, font_family="Poppins"),
                        ft.Container(height=4),
                        ft.Row(
                            controls=[
                                secondary_text("Fecha:"),
                                body_text(order.date_str)
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                        ),
                        ft.Row(
                            controls=[
                                secondary_text("Total pagado:"),
                                price_text(format_price(order.total), color=PRIMARY_OLIVE)
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                        ),
                    ],
                    spacing=6
                ),
                padding=ft.Padding.all(16),
                bgcolor=CREAM_BG,
                border_radius=ft.BorderRadius.all(12),
                width=340
            ),
            ft.Container(height=20),
            PrimaryButton(
                text="Ver mis pedidos",
                icon=ft.Icons.RECEIPT_LONG,
                on_click=lambda e: on_view_orders(),
                expand=True,
                height=48
            ),
            ft.Container(height=8),
            SecondaryButton(
                text="Seguir comprando",
                icon=ft.Icons.SHOPPING_BAG,
                on_click=lambda e: on_continue_shopping(),
                expand=True,
                height=48
            )
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=8
    )

    return ft.Container(
        content=ft.Container(
            content=card_content,
            width=420,
            bgcolor=WHITE_SURFACE,
            border_radius=RADIUS_LG,
            padding=ft.Padding.all(24),
            border=ft.Border.all(1, BORDER_LIGHT),
            shadow=SHADOW_SOFT
        ),
        bgcolor=CREAM_BG,
        expand=True,
        alignment=ft.Alignment.CENTER,
        padding=ft.Padding.all(16)
    )
