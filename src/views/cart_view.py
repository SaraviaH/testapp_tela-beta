"""
Cart View Component
"""
import flet as ft
from typing import List
from src.models.cart_item import CartItem
from src.utils.colors import (
    PRIMARY_OLIVE, DARK_OLIVE, BEIGE, CREAM_BG, WHITE_SURFACE,
    TEXT_PRIMARY, TEXT_SECONDARY, BORDER_LIGHT
)
from src.utils.styles import heading_medium, price_text, secondary_text, body_text, RADIUS_MD, SHADOW_SOFT
from src.utils.formatters import format_price
from src.components.cart_item_row import CartItemRow
from src.components.primary_button import PrimaryButton
from src.components.empty_state import EmptyState

def CartView(
    cart_items: List[CartItem],
    on_update_quantity: callable,
    on_remove_item: callable,
    on_navigate_checkout: callable,
    on_navigate_catalog: callable
) -> ft.Control:
    if not cart_items:
        empty = EmptyState(
            icon=ft.Icons.SHOPPING_CART_OUTLINED,
            title="Tu carrito está vacío",
            subtitle="Explora nuestro catálogo de telas boutique y agrega las mejores opciones.",
            action_button=PrimaryButton(
                text="Ver catálogo de telas",
                on_click=lambda e: on_navigate_catalog()
            )
        )
        return ft.Container(content=empty, bgcolor=CREAM_BG, expand=True)

    items_rows = [
        CartItemRow(
            item=item,
            on_quantity_change=on_update_quantity,
            on_remove=on_remove_item
        )
        for item in cart_items
    ]

    subtotal = sum(item.subtotal for item in cart_items)
    shipping = 8.00
    total = subtotal + shipping
    total_meters = sum(item.meters for item in cart_items)

    # Summary breakdown card
    summary_card = ft.Container(
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        secondary_text(f"Subtotal ({total_meters} metros)"),
                        body_text(format_price(subtotal))
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                ),
                ft.Row(
                    controls=[
                        secondary_text("Envío a domicilio"),
                        body_text(format_price(shipping))
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                ),
                ft.Divider(height=1, color=BORDER_LIGHT),
                ft.Row(
                    controls=[
                        heading_medium("Total"),
                        ft.Text(
                            format_price(total),
                            size=20,
                            weight=ft.FontWeight.BOLD,
                            color=PRIMARY_OLIVE,
                            font_family="Poppins"
                        )
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                ),
                ft.Container(height=8),
                PrimaryButton(
                    text="Finalizar compra",
                    icon=ft.Icons.ARROW_FORWARD,
                    on_click=lambda e: on_navigate_checkout(),
                    expand=True,
                    height=48
                )
            ],
            spacing=10
        ),
        padding=ft.Padding.all(16),
        bgcolor=WHITE_SURFACE,
        border_radius=RADIUS_MD,
        border=ft.Border.all(1, BORDER_LIGHT),
        shadow=SHADOW_SOFT
    )

    content_scroll = ft.Column(
        controls=[
            heading_medium(f"Carrito de compras ({len(cart_items)} productos)"),
            ft.Container(height=8),
            ft.Column(controls=items_rows),
            ft.Container(height=12),
            summary_card,
            ft.Container(height=24)
        ],
        scroll=ft.ScrollMode.AUTO,
        expand=True
    )

    return ft.Container(
        content=content_scroll,
        bgcolor=CREAM_BG,
        padding=ft.Padding.all(16),
        expand=True
    )
