"""
Order Detail View Component
"""
import flet as ft
from src.models.order import Order
from src.utils.colors import (
    PRIMARY_OLIVE, DARK_OLIVE, BEIGE, CREAM_BG, WHITE_SURFACE,
    TEXT_PRIMARY, TEXT_SECONDARY, BORDER_LIGHT
)
from src.utils.styles import heading_large, heading_medium, secondary_text, body_text, price_text, RADIUS_MD, SHADOW_SOFT
from src.utils.formatters import format_price, format_price_per_meter
from src.components.status_badge import StatusBadge

def OrderDetailView(
    order: Order,
    on_back: callable
) -> ft.Control:
    header_card = ft.Container(
        content=ft.Row(
            controls=[
                ft.Column(
                    controls=[
                        heading_large(order.order_number),
                        secondary_text(f"Fecha: {order.date_str}")
                    ],
                    spacing=2
                ),
                StatusBadge(order.status)
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER
        ),
        padding=ft.Padding.all(16),
        bgcolor=WHITE_SURFACE,
        border_radius=RADIUS_MD,
        border=ft.Border.all(1, BORDER_LIGHT),
        shadow=SHADOW_SOFT
    )

    # Products List
    product_rows = []
    for item in order.items:
        row = ft.Container(
            content=ft.Row(
                controls=[
                    ft.Image(
                        src=item.product.image_path,
                        width=54,
                        height=54,
                        fit=ft.BoxFit.COVER,
                        border_radius=RADIUS_MD
                    ),
                    ft.Column(
                        controls=[
                            body_text(item.product.name),
                            secondary_text(f"{item.meters} m x {format_price_per_meter(item.product.price_per_meter)}")
                        ],
                        spacing=2,
                        expand=True
                    ),
                    price_text(format_price(item.subtotal), color=PRIMARY_OLIVE)
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER
            ),
            padding=ft.Padding.symmetric(vertical=6)
        )
        product_rows.append(row)

    products_card = ft.Container(
        content=ft.Column(
            controls=[
                heading_medium("Productos comprados"),
                ft.Column(controls=product_rows, spacing=4),
                ft.Divider(height=1, color=BORDER_LIGHT),
                ft.Row(controls=[secondary_text("Subtotal"), body_text(format_price(order.subtotal))], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Row(controls=[secondary_text("Envío"), body_text(format_price(order.shipping_cost))], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Row(controls=[heading_medium("Total"), ft.Text(format_price(order.total), size=18, weight=ft.FontWeight.BOLD, color=PRIMARY_OLIVE, font_family="Poppins")], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ],
            spacing=10
        ),
        padding=ft.Padding.all(16),
        bgcolor=WHITE_SURFACE,
        border_radius=RADIUS_MD,
        border=ft.Border.all(1, BORDER_LIGHT),
        shadow=SHADOW_SOFT
    )

    delivery_card = ft.Container(
        content=ft.Column(
            controls=[
                heading_medium("Datos de entrega y pago"),
                ft.Row(controls=[secondary_text("Cliente:"), body_text(order.customer_name)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Row(controls=[secondary_text("Teléfono:"), body_text(order.customer_phone)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Row(controls=[secondary_text("Dirección:"), body_text(order.delivery_address)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Row(controls=[secondary_text("Método de pago:"), body_text(order.payment_method)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ],
            spacing=8
        ),
        padding=ft.Padding.all(16),
        bgcolor=WHITE_SURFACE,
        border_radius=RADIUS_MD,
        border=ft.Border.all(1, BORDER_LIGHT),
        shadow=SHADOW_SOFT
    )

    content_scroll = ft.Column(
        controls=[
            ft.Row(
                controls=[
                    ft.IconButton(
                        icon=ft.Icons.ARROW_BACK,
                        icon_color=TEXT_PRIMARY,
                        on_click=lambda e: on_back()
                    ),
                    heading_medium("Detalle del pedido")
                ],
                vertical_alignment=ft.CrossAxisAlignment.CENTER
            ),
            header_card,
            products_card,
            delivery_card,
            ft.Container(height=24)
        ],
        scroll=ft.ScrollMode.AUTO,
        spacing=14,
        expand=True
    )

    return ft.Container(
        content=content_scroll,
        bgcolor=CREAM_BG,
        padding=ft.Padding.all(16),
        expand=True
    )
